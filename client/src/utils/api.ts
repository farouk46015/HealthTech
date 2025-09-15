export const getApiBaseUrl = () => {
  const baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000';
  // Remove trailing slash to avoid double slashes
  return baseUrl.endsWith('/') ? baseUrl.slice(0, -1) : baseUrl;
};

const API_BASE_URL = getApiBaseUrl();

export const apiEndpoints = {
  patients: `${API_BASE_URL}/api/patients/`,
  patient: (id: string | number) => `${API_BASE_URL}/api/patients/${id}/`,
};

export { API_BASE_URL };
