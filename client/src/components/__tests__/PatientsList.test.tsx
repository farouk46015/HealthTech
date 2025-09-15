import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import PatientsList from '../PatientsList'
import { PatientsResponse } from '../../types/patient'

// Mock the API utility
jest.mock('../../utils/api', () => ({
  apiEndpoints: {
    patients: 'http://localhost:8000/api/patients/',
  },
}))

const mockPatientsResponse: PatientsResponse = {
  count: 2,
  next: null,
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
    {
      id: 2,
      first_name: 'Jane',
      last_name: 'Smith',
      dob: '1995-05-15',
      sex: 'Female',
      ethnic_background: 'Asian',
    },
  ],
}

describe('PatientsList Component', () => {
  beforeEach(() => {
    // Reset fetch mock before each test
    ;(global.fetch as jest.Mock).mockClear()
  })

  it('renders loading state initially', () => {
    // Mock fetch to never resolve
    ;(global.fetch as jest.Mock).mockImplementation(() => new Promise(() => {}))

    render(<PatientsList />)
    
    expect(screen.getByRole('generic')).toHaveClass('animate-spin')
  })

  it('renders patients list after successful fetch', async () => {
    // Mock successful API response
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatientsResponse,
    })

    render(<PatientsList />)

    // Wait for loading to complete
    await waitFor(() => {
      expect(screen.getByText('Patients Directory')).toBeInTheDocument()
    })

    // Check if patients are rendered
    expect(screen.getByText('John Doe')).toBeInTheDocument()
    expect(screen.getByText('Jane Smith')).toBeInTheDocument()
    
    // Check patient count
    expect(screen.getByText('2')).toBeInTheDocument() // Total count in stats card
    expect(screen.getByText('Total patients: 2')).toBeInTheDocument() // Footer stats
  })

  it('renders error state when fetch fails', async () => {
    // Mock failed API response
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: false,
      status: 500,
    })

    render(<PatientsList />)

    await waitFor(() => {
      expect(screen.getByText('Error')).toBeInTheDocument()
      expect(screen.getByText('Failed to fetch patients')).toBeInTheDocument()
    })
  })

  it('renders empty state when no patients exist', async () => {
    // Mock empty response
    const emptyResponse: PatientsResponse = {
      count: 0,
      next: null,
      previous: null,
      results: [],
    }

    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => emptyResponse,
    })

    render(<PatientsList />)

    await waitFor(() => {
      expect(screen.getByText('No patients found')).toBeInTheDocument()
      expect(screen.getByText('Start by adding your first patient record')).toBeInTheDocument()
    })
  })

  it('displays patient information correctly', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatientsResponse,
    })

    render(<PatientsList />)

    await waitFor(() => {
      // Check patient names
      expect(screen.getByText('John Doe')).toBeInTheDocument()
      expect(screen.getByText('Jane Smith')).toBeInTheDocument()

      // Check patient IDs
      expect(screen.getByText('#1')).toBeInTheDocument()
      expect(screen.getByText('#2')).toBeInTheDocument()

      // Check dates and ages
      expect(screen.getByText('Jan 1, 1990')).toBeInTheDocument()
      expect(screen.getByText('May 15, 1995')).toBeInTheDocument()
      
      // Check sex badges
      expect(screen.getByText('Male')).toBeInTheDocument()
      expect(screen.getByText('Female')).toBeInTheDocument()

      // Check ethnic background badges
      expect(screen.getByText('White')).toBeInTheDocument()
      expect(screen.getByText('Asian')).toBeInTheDocument()
    })
  })

  it('creates correct links to patient detail pages', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatientsResponse,
    })

    render(<PatientsList />)

    await waitFor(() => {
      const johnLink = screen.getByRole('link', { name: /john doe/i })
      const janeLink = screen.getByRole('link', { name: /jane smith/i })

      expect(johnLink).toHaveAttribute('href', '/patient/1')
      expect(janeLink).toHaveAttribute('href', '/patient/2')
    })
  })

  it('calculates and displays patient ages correctly', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatientsResponse,
    })

    render(<PatientsList />)

    await waitFor(() => {
      // Calculate expected ages (approximate)
      const currentYear = new Date().getFullYear()
      const johnAge = currentYear - 1990
      const janeAge = currentYear - 1995

      expect(screen.getByText(`Age: ${johnAge}`)).toBeInTheDocument()
      expect(screen.getByText(`Age: ${janeAge}`)).toBeInTheDocument()
    })
  })

  it('handles network errors gracefully', async () => {
    // Mock network error
    ;(global.fetch as jest.Mock).mockRejectedValueOnce(new Error('Network error'))

    render(<PatientsList />)

    await waitFor(() => {
      expect(screen.getByText('Error')).toBeInTheDocument()
      expect(screen.getByText('Network error')).toBeInTheDocument()
    })
  })

  it('calls the correct API endpoint', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatientsResponse,
    })

    render(<PatientsList />)

    await waitFor(() => {
      expect(global.fetch).toHaveBeenCalledWith('http://localhost:8000/api/patients/')
    })
  })

  it('displays last updated timestamp', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatientsResponse,
    })

    render(<PatientsList />)

    await waitFor(() => {
      const today = new Date().toLocaleDateString()
      expect(screen.getByText(`Last updated: ${today}`)).toBeInTheDocument()
    })
  })
})
