import axios from 'axios'
import { toast } from 'react-toastify'

export const ENDPOINTS = {
    LOGIN: ()=> "/users/login",
    CREATE_HABIT: ()=> "/habit/create-habit",
    GET_HABIT: ()=> "/habit/get-habit",
    EDIT_HABIT: (id)=> `/habit/editHabit/${id}`,
    DELETE_HABIT: (id)=>`/habit/delete-habit/${id}`
}


export const instance = axios.create({
    baseURL: "http://127.0.0.1:8000/"
})

instance.interceptors.request.use(config => {
    const token = localStorage.getItem("token");
    if (token){
        config.headers.Authorization = `Bearer ${token}`
    }
    return config
}, error => {return Promise.reject(error)})

instance.interceptors.response.use(res => res, error => {
    if(error.response?.status === 401){
        localStorage.removeItem("token");
        toast.error("invalid credentials")
        window.location.href = "/"
    }

    return Promise.reject(error);
})