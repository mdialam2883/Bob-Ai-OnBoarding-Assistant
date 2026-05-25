/**
 * API client configuration and base service
 */
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

// Create axios instance
export const api = axios.create({
  baseURL: `${API_BASE_URL}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle errors (but allow guest access)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Only redirect to login if we have a token that's invalid
    // If no token, allow guest access
    if (error.response?.status === 401 && localStorage.getItem('access_token')) {
      localStorage.removeItem('access_token');
      // Don't redirect for now, just clear token
      console.log('Token expired, continuing as guest');
    }
    return Promise.reject(error);
  }
);

export default api;
