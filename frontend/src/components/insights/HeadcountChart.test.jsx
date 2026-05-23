import { render, screen } from '@testing-library/react'
import { describe, it, expect } from 'vitest'
import HeadcountChart from './HeadcountChart'

const mockData = [
    { country: 'United States', headcount: 500 },
    { country: 'India', headcount: 300 },
    { country: 'United Kingdom', headcount: 200 },
]

describe('HeadcountChart', () => {
    it('renders chart title', () => {
        render(<HeadcountChart data={mockData} />)
        expect(screen.getByText('Headcount by Country')).toBeInTheDocument()
    })

    it('renders country names', () => {
        render(<HeadcountChart data={mockData} />)
        expect(screen.getByText('United States')).toBeInTheDocument()
        expect(screen.getByText('India')).toBeInTheDocument()
        expect(screen.getByText('United Kingdom')).toBeInTheDocument()
    })

    it('renders empty state when no data', () => {
        render(<HeadcountChart data={[]} />)
        expect(screen.getByText('No data available')).toBeInTheDocument()
    })
})