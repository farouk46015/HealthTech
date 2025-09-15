import { render, screen, waitFor, fireEvent } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { useRouter } from 'next/navigation'
import PatientDetail from '../PatientDetail'
import { Patient } from '../../types/patient'

// Mock the API utility
jest.mock('../../utils/api', () => ({
  apiEndpoints: {
    patient: (id: string) => `http://localhost:8000/api/patients/${id}/`,
  },
}))

const mockPatient: Patient = {
  id: 1,
  first_name: 'John',
  last_name: 'Doe',
  dob: '1990-01-01',
  sex: 'Male',
  ethnic_background: 'White',
}

const mockRouter = {
  push: jest.fn(),
  replace: jest.fn(),
  prefetch: jest.fn(),
  back: jest.fn(),
  forward: jest.fn(),
  refresh: jest.fn(),
}

// Mock useRouter
jest.mock('next/navigation', () => ({
  useRouter: () => mockRouter,
}))

describe('PatientDetail Component', () => {
  beforeEach(() => {
    // Reset all mocks before each test
    jest.clearAllMocks()
    ;(global.fetch as jest.Mock).mockClear()
  })

  it('renders loading state initially', () => {
    // Mock fetch to never resolve
    ;(global.fetch as jest.Mock).mockImplementation(() => new Promise(() => {}))

    render(<PatientDetail patientId="1" />)
    
    expect(screen.getByRole('generic')).toHaveClass('animate-spin')
  })

  it('renders patient details after successful fetch', async () => {
    // Mock successful API response
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      expect(screen.getByText('Patient Profile')).toBeInTheDocument()
      expect(screen.getByText('John Doe')).toBeInTheDocument()
      expect(screen.getByText('Patient ID: #1')).toBeInTheDocument()
    })

    // Check personal information section
    expect(screen.getByText('Personal Information')).toBeInTheDocument()
    expect(screen.getByText('John')).toBeInTheDocument()
    expect(screen.getByText('Doe')).toBeInTheDocument()
    expect(screen.getByText('January 1, 1990')).toBeInTheDocument()

    // Check demographics section
    expect(screen.getByText('Demographics')).toBeInTheDocument()
    expect(screen.getByText('Male')).toBeInTheDocument()
    expect(screen.getByText('White')).toBeInTheDocument()

    // Check quick stats
    expect(screen.getByText('Quick Stats')).toBeInTheDocument()
    const currentYear = new Date().getFullYear()
    const expectedAge = currentYear - 1990
    expect(screen.getByText(expectedAge.toString())).toBeInTheDocument()
  })

  it('renders error state when fetch fails', async () => {
    // Mock failed API response
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: false,
      status: 404,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      expect(screen.getByText('Error')).toBeInTheDocument()
      expect(screen.getByText('Failed to fetch patient details')).toBeInTheDocument()
    })
  })

  it('renders not found state when patient does not exist', async () => {
    // Mock successful response but with null patient
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => null,
    })

    render(<PatientDetail patientId="999" />)

    await waitFor(() => {
      expect(screen.getByText('Patient not found.')).toBeInTheDocument()
    })
  })

  it('navigates back to patients list when back button is clicked', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const backButton = screen.getByText('Back to List')
      fireEvent.click(backButton)
      expect(mockRouter.push).toHaveBeenCalledWith('/')
    })
  })

  it('shows delete confirmation modal when delete button is clicked', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const deleteButton = screen.getByText('Delete Patient')
      fireEvent.click(deleteButton)
    })

    // Check if confirmation modal appears
    expect(screen.getByText('Delete Patient')).toBeInTheDocument()
    expect(screen.getByText(/Are you sure you want to delete John Doe/)).toBeInTheDocument()
    expect(screen.getByText('This action cannot be undone.')).toBeInTheDocument()
  })

  it('cancels delete when cancel button is clicked in modal', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const deleteButton = screen.getByText('Delete Patient')
      fireEvent.click(deleteButton)
    })

    // Click cancel button
    const cancelButton = screen.getByText('Cancel')
    fireEvent.click(cancelButton)

    // Modal should disappear
    await waitFor(() => {
      expect(screen.queryByText(/Are you sure you want to delete/)).not.toBeInTheDocument()
    })
  })

  it('deletes patient and navigates back when confirmed', async () => {
    // Mock fetch for getting patient details
    ;(global.fetch as jest.Mock)
      .mockResolvedValueOnce({
        ok: true,
        json: async () => mockPatient,
      })
      // Mock fetch for delete request
      .mockResolvedValueOnce({
        ok: true,
      })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const deleteButton = screen.getByText('Delete Patient')
      fireEvent.click(deleteButton)
    })

    // Click delete button in modal
    const confirmDeleteButton = screen.getByRole('button', { name: 'Delete' })
    fireEvent.click(confirmDeleteButton)

    await waitFor(() => {
      // Check if delete API was called
      expect(global.fetch).toHaveBeenCalledWith(
        'http://localhost:8000/api/patients/1/',
        { method: 'DELETE' }
      )
      // Check if navigation occurred
      expect(mockRouter.push).toHaveBeenCalledWith('/')
    })
  })

  it('shows error when delete fails', async () => {
    // Mock fetch for getting patient details
    ;(global.fetch as jest.Mock)
      .mockResolvedValueOnce({
        ok: true,
        json: async () => mockPatient,
      })
      // Mock failed delete request
      .mockResolvedValueOnce({
        ok: false,
        status: 500,
      })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const deleteButton = screen.getByText('Delete Patient')
      fireEvent.click(deleteButton)
    })

    // Click delete button in modal
    const confirmDeleteButton = screen.getByRole('button', { name: 'Delete' })
    fireEvent.click(confirmDeleteButton)

    await waitFor(() => {
      expect(screen.getByText('Failed to delete patient')).toBeInTheDocument()
    })
  })

  it('calls the correct API endpoints', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      expect(global.fetch).toHaveBeenCalledWith('http://localhost:8000/api/patients/1/')
    })
  })

  it('calculates patient age correctly', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const currentYear = new Date().getFullYear()
      const expectedAge = currentYear - 1990
      
      // Age should appear in both the detailed view and quick stats
      const ageElements = screen.getAllByText(expectedAge.toString())
      expect(ageElements.length).toBeGreaterThan(0)
      
      // Check age label in detailed view
      expect(screen.getByText(`Age: ${expectedAge} years`)).toBeInTheDocument()
    })
  })

  it('handles network errors gracefully', async () => {
    // Mock network error
    ;(global.fetch as jest.Mock).mockRejectedValueOnce(new Error('Network error'))

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      expect(screen.getByText('Error')).toBeInTheDocument()
      expect(screen.getByText('Network error')).toBeInTheDocument()
    })
  })

  it('disables delete button while deleting', async () => {
    // Mock fetch for getting patient details
    ;(global.fetch as jest.Mock)
      .mockResolvedValueOnce({
        ok: true,
        json: async () => mockPatient,
      })
      // Mock slow delete request
      .mockImplementation(() => new Promise(resolve => setTimeout(resolve, 1000)))

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      const deleteButton = screen.getByText('Delete Patient')
      fireEvent.click(deleteButton)
    })

    // Click delete button in modal
    const confirmDeleteButton = screen.getByRole('button', { name: 'Delete' })
    fireEvent.click(confirmDeleteButton)

    // Button should show loading state
    await waitFor(() => {
      expect(screen.getByText('...')).toBeInTheDocument()
    })
  })

  it('displays patient status as active', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockPatient,
    })

    render(<PatientDetail patientId="1" />)

    await waitFor(() => {
      expect(screen.getByText('Active Patient Record')).toBeInTheDocument()
    })
  })
})
