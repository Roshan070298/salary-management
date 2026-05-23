import api from './axios'

export const getCountries = () =>
    api.get('/countries')

export const createCountry = (data) =>
    api.post('/countries', data)

export const updateCountry = (id, data) =>
    api.patch(`/countries/${id}`, data)

export const deleteCountry = (id) =>
    api.delete(`/countries/${id}`)