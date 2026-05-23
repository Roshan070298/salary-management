import { render, screen } from '@testing-library/react'
import { describe, it, expect } from 'vitest'
import SalaryStatsCard from './SalaryStatsCard'

const mockStats = {
    min_salary: 50000,
    max_salary: 150000,
    avg_salary: 95000,
    headcount: 10
}

describe('SalaryStatsCard', () => {
    it('renders all salary stats', () => {
        render(<SalaryStatsCard stats={mockStats} country="United States" />)
        expect(screen.getByText('United States')).toBeInTheDocument()
        expect(screen.getByText('50,000')).toBeInTheDocument()
        expect(screen.getByText('150,000')).toBeInTheDocument()
        expect(screen.getByText('95,000')).toBeInTheDocument()
        expect(screen.getByText('10')).toBeInTheDocument()
    })

    it('renders loading state', () => {
        render(<SalaryStatsCard stats={null} country="United States" loading={true} />)
        expect(screen.getByText('Loading...')).toBeInTheDocument()
    })

    it('renders empty state when no stats', () => {
        render(<SalaryStatsCard stats={null} country="United States" loading={false} />)
        expect(screen.getByText('No data available')).toBeInTheDocument()
    })
})