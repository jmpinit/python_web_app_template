import React, { useEffect, useState } from 'react';

const mainStyle = { padding: '2rem' };

export default function App() {
  const [status, setStatus] = useState('checking');

  useEffect(() => {
    fetch('/api/health')
      .then((response) => response.json())
      .then((payload) => setStatus(payload.status || 'unknown'))
      .catch(() => setStatus('error'));
  }, []);

  return (
    <main style={mainStyle}>
      <h1>{{ cookiecutter.project_name }}</h1>
      <p>Backend health: {status}</p>
      <p>Edit <code>{{ cookiecutter.package_name }}/app/src/App.jsx</code> to start building.</p>
    </main>
  );
}
