const form = document.getElementById('register-form');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form));

  const response = await fetch('/api/auth/register/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  const result = await response.json();

  if (response.ok) {
    showMessage('Account created! Redirecting to login...', 'success');
    setTimeout(() => (window.location.href = '/login/'), 1500);
  } else {
    showMessage(getErrorText(result), 'danger');
  }
});