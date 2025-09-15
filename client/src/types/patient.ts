export interface Patient {
  id: number;
  first_name: string;
  last_name: string;
  dob: string;
  sex: string;
  ethnic_background: string;
}

export interface PatientsResponse {
  count: number;
  next: string | null;
  previous: string | null;
  results: Patient[];
}
