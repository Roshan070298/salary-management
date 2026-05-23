import { Card, Table } from 'antd'

const HeadcountChart = ({ data = [] }) => {
    if (!data.length) return <div>No data available</div>

    const columns = [
        {
            title: 'Country',
            dataIndex: 'country',
            key: 'country',
        },
        {
            title: 'Headcount',
            dataIndex: 'headcount',
            key: 'headcount',
            sorter: (a, b) => b.headcount - a.headcount,
        }
    ]

    return (
        <Card title="Headcount by Country">
            <Table
                columns={columns}
                dataSource={data}
                rowKey="country"
                pagination={false}
            />
        </Card>
    )
}

export default HeadcountChart