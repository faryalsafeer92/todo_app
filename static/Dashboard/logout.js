document.addEventListener('DOMContentLoaded', function () {
  const logoutBtn = document.getElementById('logoutBtn');
  const message = document.getElementById('message');
  const csrftoken = document.querySelector('[name=csrf-token]').content;

  logoutBtn.addEventListener('click', async function () {
    try {
      const response = await fetch('http://127.0.0.1:8000/api/logout_', {
        method: 'POST',
        headers:{
            'X-CSRFToken': csrftoken,
        },
        credentials: 'include'
      });

      const result = await response.json();

      if (response.ok) {
        message.classList.remove('text-danger');
        message.classList.add('text-success');
        message.innerText = result.message;

        // redirect to login page
        setTimeout(() => {
          window.location.href = '/Auth_views/login_view';
        }, 1000);
      } else {
        message.classList.remove('text-success');
        message.classList.add('text-danger');
        message.innerText = 'Logout failed';
      }
    } catch (error) {
      console.error('Error:', error);
      message.innerText = 'Something went wrong';
    }
  });
});