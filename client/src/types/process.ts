export interface ProcessData {
  success: boolean
  patient: {
    weight: {
      value: number
      unit: string
    }
    height: {
      value: number
      unit: string
    }
  }
  results: Array<[number, number]> // [concentration, duration_30_m]
}

export interface ChartDataPoint {
  concentration: number
  duration: number
}
