import { getApiBaseUrl } from '../api'

// Mock environment variable
const originalEnv = process.env.NEXT_PUBLIC_API_BASE_URL

describe('API Utility', () => {
  beforeEach(() => {
    jest.resetModules()
  })

  afterEach(() => {
    // Restore original environment variable
    if (originalEnv) {
      process.env.NEXT_PUBLIC_API_BASE_URL = originalEnv
    } else {
      delete process.env.NEXT_PUBLIC_API_BASE_URL
    }
  })

  describe('getApiBaseUrl', () => {
    it('uses environment variable when available', () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://production-api.com'
      expect(getApiBaseUrl()).toBe('http://production-api.com')
    })

    it('falls back to default URL when environment variable is not set', () => {
      delete process.env.NEXT_PUBLIC_API_BASE_URL
      expect(getApiBaseUrl()).toBe('http://127.0.0.1:8000')
    })
  })

  describe('apiEndpoints', () => {
    beforeEach(() => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://localhost:8000'
    })

    it('generates correct patients endpoint', async () => {
      const { apiEndpoints } = await import('../api')
      expect(apiEndpoints.patients).toBe('http://localhost:8000/api/patients/')
    })

    it('generates correct patient endpoint with string ID', async () => {
      const { apiEndpoints } = await import('../api')
      const endpoint = apiEndpoints.patient('123')
      expect(endpoint).toBe('http://localhost:8000/api/patients/123/')
    })

    it('generates correct patient endpoint with number ID', async () => {
      const { apiEndpoints } = await import('../api')
      const endpoint = apiEndpoints.patient(456)
      expect(endpoint).toBe('http://localhost:8000/api/patients/456/')
    })

    it('handles special characters in patient ID', async () => {
      const { apiEndpoints } = await import('../api')
      const endpoint = apiEndpoints.patient('abc-123')
      expect(endpoint).toBe('http://localhost:8000/api/patients/abc-123/')
    })
  })

  describe('URL construction with different base URLs', () => {
    it('handles base URL without trailing slash', async () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://api.test.com'
      const { apiEndpoints } = await import('../api')
      expect(apiEndpoints.patients).toBe('http://api.test.com/api/patients/')
    })

    it('handles base URL with trailing slash', async () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://api.test.com/'
      const { apiEndpoints } = await import('../api')
      expect(apiEndpoints.patients).toBe('http://api.test.com/api/patients/')
    })
  })
})
