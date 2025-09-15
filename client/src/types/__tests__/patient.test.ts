import { Patient, PatientsResponse } from '../patient'

describe('Patient Types', () => {
  describe('Patient interface', () => {
    it('should have all required properties', () => {
      const patient: Patient = {
        id: 1,
        first_name: 'John',
        last_name: 'Doe',
        dob: '1990-01-01',
        sex: 'Male',
        ethnic_background: 'White',
      }

      expect(patient.id).toBe(1)
      expect(patient.first_name).toBe('John')
      expect(patient.last_name).toBe('Doe')
      expect(patient.dob).toBe('1990-01-01')
      expect(patient.sex).toBe('Male')
      expect(patient.ethnic_background).toBe('White')
    })

    it('should accept different sex values', () => {
      const malePatient: Patient = {
        id: 1,
        first_name: 'John',
        last_name: 'Doe',
        dob: '1990-01-01',
        sex: 'Male',
        ethnic_background: 'White',
      }

      const femalePatient: Patient = {
        id: 2,
        first_name: 'Jane',
        last_name: 'Smith',
        dob: '1995-05-15',
        sex: 'Female',
        ethnic_background: 'Asian',
      }

      const otherPatient: Patient = {
        id: 3,
        first_name: 'Alex',
        last_name: 'Taylor',
        dob: '1988-11-30',
        sex: 'Other',
        ethnic_background: 'Other',
      }

      expect(malePatient.sex).toBe('Male')
      expect(femalePatient.sex).toBe('Female')
      expect(otherPatient.sex).toBe('Other')
    })
  })

  describe('PatientsResponse interface', () => {
    it('should have all required properties', () => {
      const response: PatientsResponse = {
        count: 5,
        next: 'http://api.example.com/patients/?page=2',
        previous: null,
        results: [
          {
            id: 1,
            first_name: 'John',
            last_name: 'Doe',
            dob: '1990-01-01',
            sex: 'Male',
            ethnic_background: 'White',
          },
        ],
      }

      expect(response.count).toBe(5)
      expect(response.next).toBe('http://api.example.com/patients/?page=2')
      expect(response.previous).toBeNull()
      expect(response.results).toHaveLength(1)
      expect(response.results[0].first_name).toBe('John')
    })

    it('should handle empty results', () => {
      const emptyResponse: PatientsResponse = {
        count: 0,
        next: null,
        previous: null,
        results: [],
      }

      expect(emptyResponse.count).toBe(0)
      expect(emptyResponse.next).toBeNull()
      expect(emptyResponse.previous).toBeNull()
      expect(emptyResponse.results).toHaveLength(0)
    })

    it('should handle pagination', () => {
      const paginatedResponse: PatientsResponse = {
        count: 100,
        next: 'http://api.example.com/patients/?page=3',
        previous: 'http://api.example.com/patients/?page=1',
        results: [],
      }

      expect(paginatedResponse.count).toBe(100)
      expect(paginatedResponse.next).toBe('http://api.example.com/patients/?page=3')
      expect(paginatedResponse.previous).toBe('http://api.example.com/patients/?page=1')
    })
  })
})
