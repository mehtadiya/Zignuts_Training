function showMessage(text, type) {
  const box = document.getElementById('message');
  box.textContent = text;
  box.className = `alert alert-${type}`;
}

function getErrorText(data) {
  return Object.entries(data)
    .map(([field, value]) => `${field}: ${[].concat(value).join(' ')}`)
    .join('\n');
}

function goToLogin() {
  localStorage.removeItem('access');
  localStorage.removeItem('refresh');
  window.location.href = '/login/';
}

async function authFetch(url, options = {}) {
  const send = () => fetch(url, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${localStorage.getItem('access')}`,
    },
  });

  let response = await send();

  if (response.status === 401) {
    const refreshResponse = await fetch('/api/auth/refresh/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh: localStorage.getItem('refresh') }),
    });
    if (!refreshResponse.ok) {
      goToLogin();
      return response;
    }
    const result = await refreshResponse.json();
    localStorage.setItem('access', result.access);
    response = await send();
  }
  return response;
}