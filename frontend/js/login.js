// Existing form, now backed by a server-issued session token.
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("login-form");
    if (!form) return;
    const username = document.getElementById("email");
    const password = document.getElementById("password");
    const remember = document.getElementById("remember");
    const button = document.getElementById("login-button");
    const remembered = localStorage.getItem("polarRememberedUsername");
    if (remembered) { username.value = remembered; remember.checked = true; }
    form.addEventListener("submit", async event => {
        event.preventDefault();
        if (!username.value.trim() || !password.value) return;
        button.disabled = true;
        try {
            const result = await loginUser({username:username.value.trim(),password:password.value});
            if (!result.token || !result.user) {
                alert(result.message || result.detail || "Sign-in failed.");
                return;
            }
            clearSession();
            setSessionToken(result.token);
            if (remember.checked) localStorage.setItem("polarRememberedUsername", username.value.trim());
            else localStorage.removeItem("polarRememberedUsername");
            window.location.href = result.user.is_staff ? "admin.html" : "../index.html";
        } catch (error) {
            alert("Could not connect. Check that the backend is running.");
        } finally {
            password.value = "";
            button.disabled = false;
        }
    });
});
