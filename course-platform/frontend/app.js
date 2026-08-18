const API = "http://localhost:8090";


async function login(event) {

    event.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const error = document.getElementById("error");

    error.innerText = "";

    try {

        const response = await fetch(
            `${API}/api/users/login`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    email: email,
                    password: password
                })
            }
        );

        if (!response.ok) {
            throw new Error("Invalid email or password");
        }

        const data = await response.json();

        if (!data.token) {
            throw new Error("Login failed. Token not received.");
        }

        localStorage.setItem("token", data.token);

        /*
         * Get current user's profile.
         * This tells us whether the user is
         * STUDENT, INSTRUCTOR or ADMIN.
         */

        const profileResponse = await fetch(
            `${API}/api/users/me`,
            {
                headers: {
                    "Authorization": `Bearer ${data.token}`
                }
            }
        );

        if (!profileResponse.ok) {
            throw new Error("Could not retrieve user profile");
        }

        const profile = await profileResponse.json();

        localStorage.setItem(
            "user",
            JSON.stringify(profile)
        );

        window.location.href = "dashboard.html";

    } catch (err) {

        error.innerText = err.message;

    }
}


async function registerUser(event) {

    event.preventDefault();

    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    const error = document.getElementById("registerError");

    error.innerText = "";

    try {

        const response = await fetch(
            `${API}/api/users`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    name: name,
                    email: email,
                    password: password,

                    // Current backend registration
                    // uses roleId 3 for students
                    roleId: 3
                })
            }
        );

        if (!response.ok) {

            const message = await response.text();

            throw new Error(
                message || "Registration failed"
            );
        }

        alert("Registration successful!");

        window.location.href = "index.html";

    } catch (err) {

        error.innerText = err.message;

    }
}


function getToken() {

    return localStorage.getItem("token");

}


function getUser() {

    const user = localStorage.getItem("user");

    return user
        ? JSON.parse(user)
        : null;

}


function authHeaders() {

    return {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${getToken()}`
    };

}


function logout() {

    localStorage.removeItem("token");
    localStorage.removeItem("user");

    window.location.href = "index.html";

}