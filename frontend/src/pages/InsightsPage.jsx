import { useState, useEffect } from 'react'
import { Typography, Select, Card, Table, message } from 'antd'
import SalaryStatsCard from '../components/insights/SalaryStatsCard'
import HeadcountChart from '../components/insights/HeadcountChart'
import DepartmentStatsTable from '../components/insights/DepartmentStatsTable'
import {
    getHeadcountByCountry,
    getDepartmentSalaryStats,
    getTopEarners,
    getSalaryStatsByCountry
} from '../api/insights'
import { getCountries } from '../api/country'

const { Title } = Typography
const { Option } = Select

const InsightsPage = () => {
    const [countries, setCountries] = useState([])
    const [selectedCountry, setSelectedCountry] = useState(null)
    const [salaryStats, setSalaryStats] = useState(null)
    const [salaryStatsLoading, setSalaryStatsLoading] = useState(false)
    const [headcount, setHeadcount] = useState([])
    const [deptStats, setDeptStats] = useState([])
    const [topEarners, setTopEarners] = useState([])

    useEffect(() => {
        const fetchData = async () => {
            try {
                const [c, h, d, t] = await Promise.all([
                    getCountries(),
                    getHeadcountByCountry(),
                    getDepartmentSalaryStats(),
                    getTopEarners()
                ])
                setCountries(c.data)
                setHeadcount(h.data)
                setDeptStats(d.data)
                setTopEarners(t.data)
            } catch {
                message.error('Failed to load insights')
            }
        }
        fetchData()
    }, [])

    const handleCountryChange = async (countryId) => {
        setSelectedCountry(countryId)
        setSalaryStatsLoading(true)
        try {
            const res = await getSalaryStatsByCountry(countryId)
            setSalaryStats(res.data)
        } catch {
            message.error('Failed to load salary stats')
        } finally {
            setSalaryStatsLoading(false)
        }
    }

    const topEarnersColumns = [
        { title: 'Name', dataIndex: 'full_name', key: 'full_name' },
        { title: 'Salary', dataIndex: 'salary', key: 'salary', render: (v) => v?.toLocaleString() },
    ]

    const selectedCountryName = countries.find(c => c.id === selectedCountry)?.name || ''

    return (
        <div style={{ padding: 24 }}>
            <Title level={2}>Salary Insights</Title>

            <Card title="Salary Stats by Country" style={{ marginBottom: 24 }}>
                <Select
                    placeholder="Select a country"
                    style={{ width: 300, marginBottom: 16 }}
                    onChange={handleCountryChange}
                >
                    {countries.map(c => (
                        <Option key={c.id} value={c.id}>{c.name}</Option>
                    ))}
                </Select>
                <SalaryStatsCard
                    stats={salaryStats}
                    country={selectedCountryName}
                    loading={salaryStatsLoading}
                />
            </Card>

            <HeadcountChart data={headcount} />

            <Card title="Department Salary Stats" style={{ marginTop: 24 }}>
                <DepartmentStatsTable data={deptStats} />
            </Card>

            <Card title="Top Earners" style={{ marginTop: 24 }}>
                <Table
                    columns={topEarnersColumns}
                    dataSource={topEarners}
                    rowKey="id"
                    pagination={false}
                />
            </Card>
        </div>
    )
}

export default InsightsPage