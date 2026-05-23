import api from './axios'

export const getEmployees = (page = 1, pageSize = 10, search = '') =>
    api.get('/employees', { params: { page, page_size: pageSize, search } })

export const getEmployee = (id) =>
    api.get(`/employees/${id}`)

export const createEmployee = (data) =>
    api.post('/employees', data)

export const updateEmployee = (id, data) =>
    api.patch(`/employees/${id}`, data)

export const deleteEmployee = (id) =>
    api.delete(`/employees/${id}`)