import { render, screen, fireEvent,  } from '@testing-library/react'
import { describe, it, expect, vi } from 'vitest'
import EmployeeTable from './EmployeeTable'

const mockEmployees = [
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
    },
    {
        id: 2,
        full_name: 'Jane Smith',
        email: 'jane@example.com',
        salary: 95000,
        currency: 'USD',
        employment_type: 'Full-time',
        city: 'London',
        country_id: 2,
        department_id: 2,
        job_title_id: 2,
    }
]

describe('EmployeeTable', () => {
    it('renders employee table with correct columns', () => {
        render(
            <EmployeeTable
            employees={mockEmployees}
            total={2}
            loading={false}
            onEdit={vi.fn()}
            onDelete={vi.fn()}
            onPageChange={vi.fn()}
            currentPage={1}
            pageSize={10}
            onPageSizeChange={vi.fn()}
/>
        )
        expect(screen.getByText('Full Name')).toBeInTheDocument()
        expect(screen.getByText('Email')).toBeInTheDocument()
        expect(screen.getByText('Salary')).toBeInTheDocument()
        expect(screen.getByText('City')).toBeInTheDocument()
    })

    it('renders employee data correctly', () => {
        render(
            <EmployeeTable
                employees={mockEmployees}
                total={2}
                loading={false}
                onEdit={vi.fn()}
                onDelete={vi.fn()}
                onPageChange={vi.fn()}
                currentPage={1}
                pageSize={10}
                onPageSizeChange={vi.fn()}
            />
        )
        expect(screen.getByText('John Doe')).toBeInTheDocument()
        expect(screen.getByText('john@example.com')).toBeInTheDocument()
        expect(screen.getByText('Jane Smith')).toBeInTheDocument()
    })

    it('calls onEdit when edit button clicked', () => {
        const onEdit = vi.fn()
        render(
            <EmployeeTable
                employees={mockEmployees}
                total={2}
                loading={false}
                onEdit={onEdit}
                onDelete={vi.fn()}
                onPageChange={vi.fn()}
            />
        )
        fireEvent.click(screen.getAllByText('Edit')[0])
        expect(onEdit).toHaveBeenCalledWith(mockEmployees[0])
    })

    it('calls onDelete when delete button clicked', async () => {
    const onDelete = vi.fn()
    render(
        <EmployeeTable
            employees={mockEmployees}
            total={2}
            loading={false}
            onEdit={vi.fn()}
            onDelete={onDelete}
            onPageChange={vi.fn()}
        />
    )
    
    // Click the Delete button to open Popconfirm
    fireEvent.click(screen.getAllByText('Delete')[0])
    
    // Click the Yes confirmation button
    const yesButton = await screen.findByText('Yes')
    fireEvent.click(yesButton)
    
    expect(onDelete).toHaveBeenCalledWith(mockEmployees[0].id)
})

    it('shows loading state', () => {
        render(
            <EmployeeTable
                employees={[]}
                total={0}
                loading={true}
                onEdit={vi.fn()}
                onDelete={vi.fn()}
                onPageChange={vi.fn()}
            />
        )
        expect(screen.getByText('Loading...')).toBeInTheDocument()
    })

    it('shows empty state when no employees', () => {
        render(
            <EmployeeTable
                employees={[]}
                total={0}
                loading={false}
                onEdit={vi.fn()}
                onDelete={vi.fn()}
                onPageChange={vi.fn()}
            />
        )
        expect(screen.getByText('No employees found')).toBeInTheDocument()
    })
})