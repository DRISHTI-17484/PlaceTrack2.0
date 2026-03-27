const API = "http://127.0.0.1:5000";

// LOGIN
async function login() {
    const email = document.getElementById("login-email").value;
    const password = document.getElementById("login-password").value;

    const res = await fetch(API + "/login", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ email, password })
    });

    const data = await res.json();
    console.log("LOGIN DATA:", data);

    if (data.userId) {
        localStorage.setItem("userId", data.userId);
        localStorage.setItem("role", data.role);  // ✅ SAVE ROLE

        document.getElementById("dashboard").style.display = "block";
        document.getElementById("login-box").style.display = "none";

        //  SHOW ADMIN PANEL
        if (data.role === "admin") {
            document.getElementById("admin-panel").style.display = "block";
        }

        document.getElementById("message").innerText = 
            "Login Successful! Role: " + data.role;

    } else {
        document.getElementById("message").innerText = "Login Failed!";
    }
}
 
// REGISTER
async function register() {
    const name = document.getElementById("register-name").value.trim();
    const email = document.getElementById("register-email").value.trim();
    const password = document.getElementById("register-password").value.trim();
    const role = document.getElementById("register-role").value;

    if (!name || !email || !password) {
        document.getElementById("message").innerText = "Please fill all fields!";
        return;
    }

    try {
        const res = await fetch(API + "/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                email: email,
                password: password,
                role: role
            })
        });

        const data = await res.json();

        console.log("REGISTER RESPONSE:", data);

        document.getElementById("message").innerText = data.msg;

    } catch (error) {
        console.error("ERROR:", error);
        document.getElementById("message").innerText = "Server error!";
    }
}
// LOAD COMPANIES
async function loadCompanies() {
    const res = await fetch(API + "/companies");
    const data = await res.json();

    const container = document.getElementById("companies-list");
    container.innerHTML = "<h3>Companies</h3>";

    data.forEach(c => {
        const div = document.createElement("div");
        div.className = "company-card";

       div.innerHTML = `
    <h4>${c.name}</h4>
    <p>Role: ${c.role}</p>
    <p>Package: ${c.package}</p>
    <p>Deadline: ${c.deadline}</p>
    <p>Slots: ${c.slots}</p>
    <button onclick="apply(${c.id})">Apply</button>
`;

        container.appendChild(div);
    });
}

// APPLY
async function apply(companyId) {
    const studentId = localStorage.getItem("userId");

    await fetch(API + "/apply", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({
            student_id: studentId,
            company_id: companyId
        })
    });

    alert("Applied Successfully!");
}

// LOAD APPLICATIONS
async function loadApplications() {
    const studentId = localStorage.getItem("userId");

    const res = await fetch(API + "/applications/" + studentId);
    const data = await res.json();

    const container = document.getElementById("applications-list");
    container.innerHTML = "<h3>My Applications</h3>";

    data.forEach(a => {
        const div = document.createElement("div");
        div.className = "company-card";

        div.innerHTML = `
            <p>Company ID: ${a.company_id}</p>
            <p>Status: ${a.status}</p>
        `;

        container.appendChild(div);
    });
   
}
// ADD COMPANY (ADMIN)
async function addCompany() {
    const name = document.getElementById("company-name").value;
    const role = document.getElementById("company-role").value;
    const pkg = document.getElementById("company-package").value;
    const deadline = document.getElementById("company-deadline").value;
    const slots = document.getElementById("company-slots").value;

    const res = await fetch(API + "/companies", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name,
            role,
            package: pkg,
            deadline,
            slots
        })
    });

    const data = await res.json();
    alert(data.msg);
}