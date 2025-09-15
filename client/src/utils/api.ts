const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000';

export const apiEndpoints = {
  patients: `${API_BASE_URL}/api/patients/`,
  patient: (id: string | number) => `${API_BASE_URL}/api/patients/${id}/`,
};

export { API_BASE_URL };
