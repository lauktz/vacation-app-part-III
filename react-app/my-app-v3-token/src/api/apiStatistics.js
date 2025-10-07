import { API_URL, getAuthHeaders } from './api';

// Get vacation statistics (past, ongoing, future)
export const getVacationStats = async () => {
  const response = await fetch(`${API_URL}/api/statistics/vacations`, {
    method: 'GET',
    headers: getAuthHeaders(),
  });

  if (!response.ok) {
    if (response.status === 401 || response.status === 403) {
      throw new Error('Authentication required or insufficient permissions');
    }
    throw new Error('Failed to fetch vacation statistics');
  }

  return await response.json();
};

// Get total users
export const getTotalUsers = async () => {
  const response = await fetch(`${API_URL}/api/statistics/users`, {
    method: 'GET',
    headers: getAuthHeaders(),
  });

  if (!response.ok) {
    if (response.status === 401 || response.status === 403) {
      throw new Error('Authentication required or insufficient permissions');
    }
    throw new Error('Failed to fetch user statistics');
  }

  return await response.json();
};

// Get total likes
export const getTotalLikes = async () => {
  const response = await fetch(`${API_URL}/api/statistics/likes`, {
    method: 'GET',
    headers: getAuthHeaders(),
  });

  if (!response.ok) {
    if (response.status === 401 || response.status === 403) {
      throw new Error('Authentication required or insufficient permissions');
    }
    throw new Error('Failed to fetch likes statistics');
  }

  return await response.json();
};

// Get likes per destination
export const getLikesPerDestination = async () => {
  const response = await fetch(`${API_URL}/api/statistics/likes-per-destination`, {
    method: 'GET',
    headers: getAuthHeaders(),
  });

  if (!response.ok) {
    if (response.status === 401 || response.status === 403) {
      throw new Error('Authentication required or insufficient permissions');
    }
    throw new Error('Failed to fetch destination statistics');
  }

  return await response.json();
};

