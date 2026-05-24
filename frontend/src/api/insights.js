import api from './axios'

export const getSalaryStatsByCountry = (countryId) =>
    api.get(`/insights/country/${countryId}/salary-stats`)

export const getAvgSalaryByJobTitleAndCountry = (countryId, jobTitleId) =>
    api.get(`/insights/country/${countryId}/job-title/${jobTitleId}/avg-salary`)

export const getHeadcountByCountry = () =>
    api.get('/insights/headcount-by-country')

export const getDepartmentSalaryStats = () =>
    api.get('/insights/department-salary-stats')

export const getTopEarners = () =>
    api.get('/insights/top-earners')