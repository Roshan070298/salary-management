import { render, screen, waitFor } from '@testing-library/react'
import { describe, it, expect, vi, beforeEach } from 'vitest'
import InsightsPage from './InsightsPage'

vi.mock('../api/insights', () => ({
    getHeadcountByCountry: vi.fn(),
    getDepartmentSalaryStats: vi.fn(),
    getTopEarners: vi.fn(),
    getSalaryStatsByCountry: vi.fn(),
}))

vi.mock('../api/country', () => ({
    getCountries: vi.fn(),
}))

import { getHeadcountByCountry, getDepartmentSalaryStats, getTopEarners } from '../api/insights'
import { getCountries } from '../api/country'

beforeEach(() => {
    getHeadcountByCountry.mockResolvedValue({
        data: [{ country: 'United States', headcount: 100 }]
    })
    getDepartmentSalaryStats.mockResolvedValue({
        data: [{ department: 'Engineering', min_salary: 70000, max_salary: 150000, avg_salary: 110000, headcount: 50 }]
    })
    getTopEarners.mockResolvedValue({
        data: [{ id: 1, full_name: 'John Doe', salary: 150000, job_title_id: 1, department_id: 1 }]
    })
    getCountries.mockResolvedValue({
        data: [{ id: 1, name: 'United States', code: 'US' }]
    })
})

describe('InsightsPage', () => {
    it('renders page title', () => {
        render(<InsightsPage />)
        expect(screen.getByText('Salary Insights')).toBeInTheDocument()
    })

    it('renders headcount section', async () => {
        render(<InsightsPage />)
        await waitFor(() => {
            expect(screen.getByText('Headcount by Country')).toBeInTheDocument()
        })
    })

    it('renders department stats section', async () => {
        render(<InsightsPage />)
        await waitFor(() => {
            expect(screen.getByText('Department')).toBeInTheDocument()
        })
    })

    it('renders top earners section', async () => {
        render(<InsightsPage />)
        await waitFor(() => {
            expect(screen.getByText('Top Earners')).toBeInTheDocument()
        })
    })
})