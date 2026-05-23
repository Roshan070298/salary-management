import { render, screen, fireEvent, } from '@testing-library/react'
import { describe, it, expect, vi } from 'vitest'
import EmployeeModal from './EmployeeModal'

const mockCountries = [
    { id: 1, name: 'United States', code: 'US' },
    { id: 2, name: 'India', code: 'IN' },
]

const mockDepartments = [
    { id: 1, name: 'Engineering' },
    { id: 2, name: 'HR' },
]

const mockJobTitles = [
    { id: 1, name: 'Software Engineer' },
    { id: 2, name: 'Product Manager' },
]

const mockEmployee = {
    id: 1,
    first_name: 'John',
    last_name: 'Doe',
    email: 'john@example.com',
    salary: 90000,
    currency: 'USD',
    employment_type: 'Full-time',
    hire_date: '2021-01-15T00:00:00',
    city: 'New York',
    country_id: 1,
    department_id: 1,
    job_title_id: 1,
}

describe('EmployeeModal', () => {
    it('renders add modal when no employee passed', () => {
        render(
            <EmployeeModal
                open={true}
                onClose={vi.fn()}
                onSubmit={vi.fn()}
                countries={mockCountries}
                departments={mockDepartments}
                jobTitles={mockJobTitles}
                employee={null}
            />
        )
        expect(screen.getByText('Add Employee')).toBeInTheDocument()
    })

    it('renders edit modal when employee passed', () => {
        render(
            <EmployeeModal
                open={true}
                onClose={vi.fn()}
                onSubmit={vi.fn()}
                countries={mockCountries}
                departments={mockDepartments}
                jobTitles={mockJobTitles}
                employee={mockEmployee}
            />
        )
        expect(screen.getByText('Edit Employee')).toBeInTheDocument()
    })

    it('calls onClose when cancel clicked', () => {
        const onClose = vi.fn()
        render(
            <EmployeeModal
                open={true}
                onClose={onClose}
                onSubmit={vi.fn()}
                countries={mockCountries}
                departments={mockDepartments}
                jobTitles={mockJobTitles}
                employee={null}
            />
        )
        fireEvent.click(screen.getByText('Cancel'))
        expect(onClose).toHaveBeenCalled()
    })

    it('does not render when open is false', () => {
        render(
            <EmployeeModal
                open={false}
                onClose={vi.fn()}
                onSubmit={vi.fn()}
                countries={mockCountries}
                departments={mockDepartments}
                jobTitles={mockJobTitles}
                employee={null}
            />
        )
        expect(screen.queryByText('Add Employee')).not.toBeInTheDocument()
    })
})