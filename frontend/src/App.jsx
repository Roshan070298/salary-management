import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import { Layout, Menu } from 'antd'
import { TeamOutlined, BarChartOutlined } from '@ant-design/icons'
import EmployeesPage from './pages/EmployeePage'
import InsightsPage from './pages/InsightsPage'

const { Content, Sider } = Layout

const App = () => {
    return (
        <BrowserRouter>
            <Layout style={{ minHeight: '100vh' }}>
                <Sider>
                    <div style={{
                        color: 'white',
                        padding: '16px',
                        fontWeight: 'bold',
                        fontSize: '16px',
                        borderBottom: '1px solid #ffffff20'
                    }}>
                        Salary Manager
                    </div>
                    <Menu
                        theme="dark"
                        mode="inline"
                        defaultSelectedKeys={['employees']}
                        items={[
                            {
                                key: 'employees',
                                icon: <TeamOutlined />,
                                label: <NavLink to="/">Employees</NavLink>
                            },
                            {
                                key: 'insights',
                                icon: <BarChartOutlined />,
                                label: <NavLink to="/insights">Insights</NavLink>
                            }
                        ]}
                    />
                </Sider>
                <Layout>
                    <Content style={{ background: '#fff' }}>
                        <Routes>
                            <Route path="/" element={<EmployeesPage />} />
                            <Route path="/insights" element={<InsightsPage />} />
                        </Routes>
                    </Content>
                </Layout>
            </Layout>
        </BrowserRouter>
    )
}

export default App