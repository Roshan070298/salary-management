import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { describe, it, expect, vi, beforeEach } from 'vitest'
import EmployeesPage from './EmployeePage'

// Mock the API modules
vi.mock('../api/employee', () => ({
    getEmployees: vi.fn(),
    createEmployee: vi.fn(),
    updateEmployee: vi.fn(),
    deleteEmployee: vi.fn(),
}))

vi.mock('../api/country', () => ({
    getCountries: vi.fn(),
}))

vi.mock('../api/department', () => ({
    getDepartments: vi.fn(),
}))

vi.mock('../api/jobTitle', () => ({
    getJobTitles: vi.fn(),
}))

import { getEmployees } from '../api/employee'
import { getCountries } from '../api/country'
import { getDepartments } from '../api/department'
import { getJobTitles } from '../api/jobTitle'

const mockEmployees = {
    data: {
        items: [
            {
                id: 1,
                full_name: 'John Doe',
                email: 'john@example.com',
                salary: 90000,
                currency: 'USD',
                employment_type: 'Full-time',
                city: 'New York',
                country_id: 1,
                department_id: 1,
                job_title_id: 1,
            }
        ],
        total: 1,
        page: 1,
        page_size: 10
    }
}

beforeEach(() => {
    getEmployees.mockResolvedValue(mockEmployees)
    getCountries.mockResolvedValue({ data: [{ id: 1, name: 'United States', code: 'US' }] })
    getDepartments.mockResolvedValue({ data: [{ id: 1, name: 'Engineering' }] })
    getJobTitles.mockResolvedValue({ data: [{ id: 1, name: 'Software Engineer' }] })
})

describe('EmployeesPage', () => {
    it('renders page title', async () => {
        render(<EmployeesPage />)
        expect(screen.getByText('Employees')).toBeInTheDocument()
    })

    it('renders add employee button', async () => {
        render(<EmployeesPage />)
        expect(screen.getByText('Add Employee')).toBeInTheDocument()
    })

    it('renders search input', async () => {
        render(<EmployeesPage />)
        expect(screen.getByPlaceholderText('Search by name...')).toBeInTheDocument()
    })

    it('loads and displays employees', async () => {
        render(<EmployeesPage />)
        await waitFor(() => {
            expect(screen.getByText('John Doe')).toBeInTheDocument()
        })
    })

    it('opens add modal when add button clicked', async () => {
        render(<EmployeesPage />)
        fireEvent.click(screen.getByText('Add Employee'))
        await waitFor(() => {
            expect(screen.getByText('Add Employee', { selector: '.ant-modal-title *' })).toBeInTheDocument()
        })
    })
})