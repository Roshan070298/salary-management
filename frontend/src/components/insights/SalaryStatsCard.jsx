import { Card, Statistic, Row, Col } from 'antd'

const SalaryStatsCard = ({ stats, country, loading = false }) => {
    if (loading) return <div>Loading...</div>
    if (!stats) return <div>No data available</div>

    return (
        <Card title={country}>
            <Row gutter={16}>
                <Col span={6}>
                    <Statistic
                        title="Min Salary"
                        value={stats.min_salary}
                        precision={0}
                    />
                </Col>
                <Col span={6}>
                    <Statistic
                        title="Max Salary"
                        value={stats.max_salary}
                        precision={0}
                    />
                </Col>
                <Col span={6}>
                    <Statistic
                        title="Avg Salary"
                        value={stats.avg_salary}
                        precision={0}
                    />
                </Col>
                <Col span={6}>
                    <Statistic
                        title="Headcount"
                        value={stats.headcount}
                    />
                </Col>
            </Row>
        </Card>
    )
}

export default SalaryStatsCard