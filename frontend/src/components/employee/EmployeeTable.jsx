import { Table, Button, Space, Popconfirm } from 'antd'

const EmployeeTable = ({ employees, total, loading, onEdit, onDelete, currentPage,pageSize, onPageChange, onPageSizeChange }) => {
    if (loading) return <div>Loading...</div>
    if (!employees.length) return <div>No employees found</div>

    const columns = [
        {
            title: 'Full Name',
            dataIndex: 'full_name',
            key: 'full_name',
        },
        {
            title: 'Email',
            dataIndex: 'email',
            key: 'email',
        },
        {
            title: 'Salary',
            dataIndex: 'salary',
            key: 'salary',
            render: (salary, record) => `${record.currency} ${salary.toLocaleString()}`
        },
        {
            title: 'City',
            dataIndex: 'city',
            key: 'city',
        },
        {
            title: 'Employment Type',
            dataIndex: 'employment_type',
            key: 'employment_type',
        },
        {
            title: 'Actions',
            key: 'actions',
            render: (_, record) => (
                <Space>
                    <Button type="primary" onClick={() => onEdit(record)}>
                        Edit
                    </Button>
                    <Popconfirm
                        title="Are you sure you want to delete this employee?"
                        onConfirm={() => onDelete(record.id)}
                        okText="Yes"
                        cancelText="No"
                    >
                        <Button danger>Delete</Button>
                    </Popconfirm>
                </Space>
            )
        }
    ]

    return (
        <Table
            columns={columns}
            dataSource={employees}
            rowKey="id"
            pagination={{
            current: currentPage,
            total,
            pageSize: pageSize,
            showSizeChanger: true,
            pageSizeOptions: ['10', '20', '50', '100'],
            onChange: onPageChange,
            onShowSizeChange: (current, size) => onPageSizeChange(size),
            showTotal: (total) => `Total ${total} employees`
        }}
        />
    )
}

export default EmployeeTable