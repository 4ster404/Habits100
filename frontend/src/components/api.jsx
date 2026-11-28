import axios from 'axios'
import { toast } from 'react-toastify'

export const ENDPOINTS = {
    LOGIN: ()=> "/users/login",
    CREATE_HABIT: ()=> "/habit/create-habit",
    GET_HABIT: ()=> "/habit/get-habit",
    EDIT_HABIT: ()=> "/habit/edit-habit-by-id",
    DELETE_HABIT: ()=>"/habit/delete-habit-by-id"
}


export const instance = axios.create({
    baseURL: "http://127.0.0.1:8000/"
})

instance.interceptors.response.use(res => res, error => {
    if(error.response.status === 401){
        localStorage.removeItem("token");
        toast.error("invalid credentials")
        // window.location.href = "/"
    }

    return Promise.reject(error);
})