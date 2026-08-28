import type {Post, School, Stats} from './types';
const base = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const token = sessionStorage.getItem('skolofeed_admin_token');
  const response = await fetch(`${base}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(token ? {Authorization: `Bearer ${token}`} : {}),
    },
    ...options,
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || `Request failed (${response.status})`);
  }

  return response.json();
}

export const api = {
  health: () => request<{status: string; service: string}>('/health'),
  stats: () => request<Stats>('/dashboard/stats'),
  schools: () => request<{items: School[]}>('/schools'),
  posts: () => request<{items: Post[]}>('/posts'),
  createSchool: (payload: Record<string, unknown>) => request<School>('/schools/onboard', {method: 'POST', body: JSON.stringify(payload)}),
  moderate: (id: string, status: 'published' | 'rejected') => request<Post>(`/posts/${id}/moderate`, {method: 'PATCH', body: JSON.stringify({status})}),
  updateSchool: (id: string, status: 'active' | 'suspended') => request<School>(`/schools/${id}`, {method: 'PATCH', body: JSON.stringify({status})}),
};

