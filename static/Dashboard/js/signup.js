// signup.js

document.addEventListener("DOMContentLoaded", function() {
  const form = document.getElementById("signupForm");
  const messageDiv = document.getElementById("message");

  form.addEventListener("submit", async function(e) {
    e.preventDefault();

    const first_name = document.getElementById("first_name").value.trim();
    const last_name = document.getElementById("last_name").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value.trim();

    // API endpoint (change this URL if needed)
    const apiUrl = "http://127.0.0.1:8000/api/signup";

    try {
      const response = await fetch(apiUrl, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          first_name:first_name,
          last_name,
          email,
          password
        }),
      });

      const data = await response.json();

      if (response.ok) {
        messageDiv.innerHTML = `<div class="alert alert-success">Signup successful! 🎉</div>`;
        form.reset();
      } else {
        messageDiv.innerHTML = `<div class="alert alert-danger">Error: ${data.detail || JSON.stringify(data)}</div>`;
      }

    } catch (error) {
      messageDiv.innerHTML = `<div class="alert alert-danger">Server error: ${error.message}</div>`;
    }
  });
});
