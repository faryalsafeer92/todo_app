document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('loginForm');
  const message = document.getElementById('message');

  form.addEventListener('submit', async function (e) {
    e.preventDefault(); // stop normal form submission

    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value.trim();
    const csrftoken = document.querySelector('[name=csrf-token]').content;

    const data = {
      username: username,
      password: password,
    };

    try {
      const response = await fetch('http://127.0.0.1:8000/api/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrftoken,
        },
        body: JSON.stringify(data),
        credentials: 'include', // important for session auth
      });

      const result = await response.json();

      if (response.ok) {
        message.classList.remove('text-danger');
        message.classList.add('text-success');
        message.innerText = 'Login successful! Redirecting...';

        // Redirect after a short delay
        setTimeout(() => {
          window.location.href = '/Auth_view/dashboard_view';
        }, 1000);

      } else {
        message.classList.remove('text-success');
        message.classList.add('text-danger');
        message.innerText = result.detail || 'Invalid credentials';
      }
    } catch (error) {
      console.error('Error:', error);
      message.innerText = 'Something went wrong. Please try again.';
    }
  });
});
