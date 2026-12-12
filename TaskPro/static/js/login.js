const form = document.getElementById('login-form');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form));

  const response = await fetch('/api/auth/login/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  const result = await response.json();

  if (response.ok) {
    localStorage.setItem('access', result.access);
    localStorage.setItem('refresh', result.refresh);
    window.location.href = '/dashboard/';
  } else {
    showMessage('Invalid username or password.', 'danger');
  }
});