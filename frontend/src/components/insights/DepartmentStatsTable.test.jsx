import { render, screen } from '@testing-library/react'
import { describe, it, expect } from 'vitest'
import DepartmentStatsTable from './DepartmentStatsTable'

const mockData = [
    {
        department: 'Engineering',
        min_salary: 70000,
        max_salary: 150000,
        avg_salary: 110000,
        headcount: 50
    },
    {
        department: 'HR',
        min_salary: 50000,
        max_salary: 90000,
        avg_salary: 70000,
        headcount: 20
    }
]

describe('DepartmentStatsTable', () => {
    it('renders table headers', () => {
        render(<DepartmentStatsTable data={mockData} />)
        expect(screen.getByText('Department')).toBeInTheDocument()
        expect(screen.getByText('Min Salary')).toBeInTheDocument()
        expect(screen.getByText('Max Salary')).toBeInTheDocument()
        expect(screen.getByText('Avg Salary')).toBeInTheDocument()
        expect(screen.getByText('Headcount')).toBeInTheDocument()
    })

    it('renders department data correctly', () => {
        render(<DepartmentStatsTable data={mockData} />)
        expect(screen.getByText('Engineering')).toBeInTheDocument()
        expect(screen.getByText('HR')).toBeInTheDocument()
    })

    it('renders empty state when no data', () => {
        render(<DepartmentStatsTable data={[]} />)
        expect(screen.getByText('No department data available')).toBeInTheDocument()
    })
})