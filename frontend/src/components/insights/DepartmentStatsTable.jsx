import { Table } from 'antd'

const DepartmentStatsTable = ({ data = [] }) => {
    if (!data.length) return <div>No department data available</div>

    const columns = [
        {
            title: 'Department',
            dataIndex: 'department',
            key: 'department',
        },
        {
            title: 'Min Salary',
            dataIndex: 'min_salary',
            key: 'min_salary',
            render: (val) => val?.toLocaleString()
        },
        {
            title: 'Max Salary',
            dataIndex: 'max_salary',
            key: 'max_salary',
            render: (val) => val?.toLocaleString()
        },
        {
            title: 'Avg Salary',
            dataIndex: 'avg_salary',
            key: 'avg_salary',
            render: (val) => val?.toLocaleString()
        },
        {
            title: 'Headcount',
            dataIndex: 'headcount',
            key: 'headcount',
        }
    ]

    return (
        <Table
            columns={columns}
            dataSource={data}
            rowKey="department"
            pagination={false}
        />
    )
}

export default DepartmentStatsTable