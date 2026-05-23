import { Modal, Form, Input, InputNumber, Select, DatePicker } from 'antd'
import { useEffect } from 'react'
import dayjs from 'dayjs'

const { Option } = Select

const EmployeeModal = ({ open, onClose, onSubmit, countries, departments, jobTitles, employee }) => {
    const [form] = Form.useForm()
    const isEdit = !!employee
    const title = isEdit ? 'Edit Employee' : 'Add Employee'

    useEffect(() => {
        if (open && employee) {
            form.setFieldsValue({
                ...employee,
                hire_date: employee.hire_date ? dayjs(employee.hire_date) : null,
            })
        } else {
            form.resetFields()
        }
    }, [open, employee, form])

    const handleOk = async () => {
        try {
            const values = await form.validateFields()
            onSubmit({
                ...values,
                hire_date: values.hire_date?.toISOString(),
            })
        } catch (error) {
            console.log(error)
        }
    }

    return (
        <Modal
            title={title}
            open={open}
            onOk={handleOk}
            onCancel={onClose}
            okText={isEdit ? 'Update' : 'Create'}
            cancelText="Cancel"
            width={600}
            destroyOnHidden
        >
            <Form form={form} layout="vertical">
                <Form.Item name="first_name" label="First Name" rules={[{ required: true }]}>
                    <Input />
                </Form.Item>
                <Form.Item name="last_name" label="Last Name" rules={[{ required: true }]}>
                    <Input />
                </Form.Item>
                <Form.Item name="email" label="Email" rules={[{ required: true, type: 'email' }]}>
                    <Input />
                </Form.Item>
                <Form.Item name="city" label="City" rules={[{ required: true }]}>
                    <Input />
                </Form.Item>
                <Form.Item name="country_id" label="Country" rules={[{ required: true }]}>
                    <Select placeholder="Select country">
                        {countries.map(c => (
                            <Option key={c.id} value={c.id}>{c.name}</Option>
                        ))}
                    </Select>
                </Form.Item>
                <Form.Item name="department_id" label="Department" rules={[{ required: true }]}>
                    <Select placeholder="Select department">
                        {departments.map(d => (
                            <Option key={d.id} value={d.id}>{d.name}</Option>
                        ))}
                    </Select>
                </Form.Item>
                <Form.Item name="job_title_id" label="Job Title" rules={[{ required: true }]}>
                    <Select placeholder="Select job title">
                        {jobTitles.map(j => (
                            <Option key={j.id} value={j.id}>{j.name}</Option>
                        ))}
                    </Select>
                </Form.Item>
                <Form.Item name="salary" label="Salary" rules={[{ required: true }]}>
                    <InputNumber style={{ width: '100%' }} min={0} />
                </Form.Item>
                <Form.Item name="currency" label="Currency" initialValue="USD">
                    <Select>
                        <Option value="USD">USD</Option>
                        <Option value="EUR">EUR</Option>
                        <Option value="GBP">GBP</Option>
                        <Option value="INR">INR</Option>
                    </Select>
                </Form.Item>
                <Form.Item name="employment_type" label="Employment Type" initialValue="Full-time">
                    <Select>
                        <Option value="Full-time">Full-time</Option>
                        <Option value="Part-time">Part-time</Option>
                        <Option value="Contract">Contract</Option>
                    </Select>
                </Form.Item>
                <Form.Item name="hire_date" label="Hire Date" rules={[{ required: true }]}>
                    <DatePicker style={{ width: '100%' }} />
                </Form.Item>
            </Form>
        </Modal>
    )
}

export default EmployeeModal