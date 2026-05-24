import { useState, useEffect } from 'react'
import { Button, Input, Typography, Space, message } from 'antd'

import EmployeeTable from '../components/employee/EmployeeTable'
import EmployeeModal from '../components/employee/EmployeeModal'

import {
    getEmployees,
    createEmployee,
    updateEmployee,
    deleteEmployee
} from '../api/employee'

import { getCountries } from '../api/country'
import { getDepartments } from '../api/department'
import { getJobTitles } from '../api/jobTitle'

const { Title } = Typography
const { Search } = Input

const EmployeesPage = () => {
    const [employees, setEmployees] = useState([])
    const [total, setTotal] = useState(0)
    const [page, setPage] = useState(1)
    const [pageSize, setPageSize] = useState(10)
    const [search, setSearch] = useState('')
    const [loading, setLoading] = useState(false)

    const [modalOpen, setModalOpen] = useState(false)
    const [selectedEmployee, setSelectedEmployee] = useState(null)

    const [countries, setCountries] = useState([])
    const [departments, setDepartments] = useState([])
    const [jobTitles, setJobTitles] = useState([])

    // Fetch employees
    useEffect(() => {
        let ignore = false

        const fetchEmployees = async () => {
            setLoading(true)

            try {
                const res = await getEmployees(page, pageSize, search)

                if (!ignore) {
                    setEmployees(res.data.items)
                    setTotal(res.data.total)
                }
            } catch {
                if (!ignore) {
                    message.error('Failed to load employees')
                }
            } finally {
                if (!ignore) {
                    setLoading(false)
                }
            }
        }

        fetchEmployees()

        return () => {
            ignore = true
        }
    }, [page, search, pageSize])

    // Fetch dropdown data
    useEffect(() => {
        let ignore = false

        const fetchDropdowns = async () => {
            try {
                const [c, d, j] = await Promise.all([
                    getCountries(),
                    getDepartments(),
                    getJobTitles()
                ])

                if (!ignore) {
                    setCountries(c.data)
                    setDepartments(d.data)
                    setJobTitles(j.data)
                }
            } catch {
                if (!ignore) {
                    message.error('Failed to load dropdown data')
                }
            }
        }

        fetchDropdowns()

        return () => {
            ignore = true
        }
    }, [])

    const refreshEmployees = async () => {
        try {
            setLoading(true)

            const res = await getEmployees(page, pageSize, search)

            setEmployees(res.data.items)
            setTotal(res.data.total)
        } catch {
            message.error('Failed to refresh employees')
        } finally {
            setLoading(false)
        }
    }

    const handleSubmit = async (values) => {
        try {
            if (selectedEmployee) {
                await updateEmployee(selectedEmployee.id, values)
                message.success('Employee updated')
            } else {
                await createEmployee(values)
                message.success('Employee created')
            }

            setModalOpen(false)
            setSelectedEmployee(null)

            await refreshEmployees()
        } catch {
            message.error('Failed to save employee')
        }
    }

    const handleEdit = (employee) => {
        setSelectedEmployee(employee)
        setModalOpen(true)
    }

    const handleDelete = async (id) => {
        try {
            await deleteEmployee(id)

            message.success('Employee deleted')

            await refreshEmployees()
        } catch {
            message.error('Failed to delete employee')
        }
    }

    const handleClose = () => {
        setModalOpen(false)
        setSelectedEmployee(null)
    }

    const handleSearch = (value) => {
        setPage(1)
        setSearch(value.trim())
    }

    return (
        <div style={{ padding: 24 }}>
            <Space
                style={{
                    width: '100%',
                    justifyContent: 'space-between',
                    marginBottom: 16
                }}
            >
                <Title level={2}>Employees</Title>

                <Button
                    type="primary"
                    onClick={() => setModalOpen(true)}
                >
                    Add Employee
                </Button>
            </Space>

            <Search
                placeholder="Search by name..."
                allowClear
                style={{ marginBottom: 16, width: 300 }}
                onSearch={handleSearch}
                onChange={(e) => {
                    if (!e.target.value) {
                        handleSearch('')
                    }
                }}
            />

            <EmployeeTable
                employees={employees}
                total={total}
                loading={loading}
                onEdit={handleEdit}
                onDelete={handleDelete}
                currentPage={page}
                onPageChange={setPage}
                pageSize={pageSize}
                onPageSizeChange={(size) => {
                setPageSize(size)
                setPage(1)
    }}
            />

            <EmployeeModal
                open={modalOpen}
                onClose={handleClose}
                onSubmit={handleSubmit}
                employee={selectedEmployee}
                countries={countries}
                departments={departments}
                jobTitles={jobTitles}
            />
        </div>
    )
}

export default EmployeesPage