import { apiEndpoints, API_BASE_URL } from '../api'

// Mock environment variable
const originalEnv = process.env.NEXT_PUBLIC_API_BASE_URL

describe('API Utility', () => {
  afterEach(() => {
    // Restore original environment variable
    process.env.NEXT_PUBLIC_API_BASE_URL = originalEnv
  })

  describe('API_BASE_URL', () => {
    it('uses environment variable when available', () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://production-api.com'
      
      // Re-import to get updated environment variable
      jest.resetModules()
      const { API_BASE_URL: updatedBaseUrl } = require('../api')
      
      expect(updatedBaseUrl).toBe('http://production-api.com')
    })

    it('falls back to default URL when environment variable is not set', () => {
      delete process.env.NEXT_PUBLIC_API_BASE_URL
      
      // Re-import to get updated environment variable
      jest.resetModules()
      const { API_BASE_URL: updatedBaseUrl } = require('../api')
      
      expect(updatedBaseUrl).toBe('http://127.0.0.1:8000')
    })
  })

  describe('apiEndpoints', () => {
    it('generates correct patients endpoint', () => {
      expect(apiEndpoints.patients).toBe('http://localhost:8000/api/patients/')
    })

    it('generates correct patient endpoint with string ID', () => {
      const endpoint = apiEndpoints.patient('123')
      expect(endpoint).toBe('http://localhost:8000/api/patients/123/')
    })

    it('generates correct patient endpoint with number ID', () => {
      const endpoint = apiEndpoints.patient(456)
      expect(endpoint).toBe('http://localhost:8000/api/patients/456/')
    })

    it('handles special characters in patient ID', () => {
      const endpoint = apiEndpoints.patient('abc-123')
      expect(endpoint).toBe('http://localhost:8000/api/patients/abc-123/')
    })

    it('uses custom base URL when environment variable is set', () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'https://api.example.com'
      
      // Re-import to get updated environment variable
      jest.resetModules()
      const { apiEndpoints: updatedEndpoints } = require('../api')
      
      expect(updatedEndpoints.patients).toBe('https://api.example.com/api/patients/')
      expect(updatedEndpoints.patient('1')).toBe('https://api.example.com/api/patients/1/')
    })
  })

  describe('URL construction', () => {
    it('handles base URL without trailing slash', () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://api.test.com'
      
      jest.resetModules()
      const { apiEndpoints: updatedEndpoints } = require('../api')
      
      expect(updatedEndpoints.patients).toBe('http://api.test.com/api/patients/')
    })

    it('handles base URL with trailing slash', () => {
      process.env.NEXT_PUBLIC_API_BASE_URL = 'http://api.test.com/'
      
      jest.resetModules()
      const { apiEndpoints: updatedEndpoints } = require('../api')
      
      expect(updatedEndpoints.patients).toBe('http://api.test.com//api/patients/')
    })
  })
})
