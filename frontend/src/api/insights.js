import api from './axios'

export const getJobTitles = () =>
    api.get('/job-titles')

export const createJobTitle = (data) =>
    api.post('/job-titles', data)

export const updateJobTitle = (id, data) =>
    api.patch(`/job-titles/${id}`, data)

export const deleteJobTitle = (id) =>
    api.delete(`/job-titles/${id}`)