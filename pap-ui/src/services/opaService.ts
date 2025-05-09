export const API_BASE = process.env.REACT_APP_OPA_URL || 'http://localhost:8181';

  export async function fetchPolicies() {
    const resp = await fetch(`${API_BASE}/v1/policies`);
    return resp.json();
  }

  export async function uploadPolicy(name: string, content: string) {
    const bundle = new FormData();
    bundle.append('file', new Blob([content], { type: 'text/plain' }), name);
    const resp = await fetch(`${API_BASE}/v1/policies/${name}`, {
      method: 'PUT',
      body: content,
    });
    return resp.ok;
  }