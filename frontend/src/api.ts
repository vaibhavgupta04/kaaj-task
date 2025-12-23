import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000/api/v1',
});

export const getLenders = async () => (await api.get('/lenders')).data;
export const createLender = async (data: any) => (await api.post('/lenders', data)).data;
export const createPolicy = async (lenderId: number, data: any) => (await api.post(`/lenders/${lenderId}/policies`, data)).data;

export const getApplications = async () => (await api.get('/applications')).data;
export const getApplication = async (id: number) => (await api.get(`/applications/${id}`)).data;
export const createApplication = async (data: any) => (await api.post('/applications', data)).data;

export default api;
