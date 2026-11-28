import Login from "./components/Login"
import './App.css'
import Navbar from "./components/Navbar"
import Habit from "./components/Habit"
import {BrowserRouter, Routes, Route} from 'react-router-dom'
import { Navigate } from "react-router-dom"
import {ToastContainer} from "react-toastify"

const ProtecteRoute = ({children}) => {
  const token = localStorage.getItem("token");
  return token ? children : <Navigate to="/"/>
}

const App = () => {
  return (
    <>
      <ToastContainer/>
      <BrowserRouter>
        <Routes>
          <Route path ="/" element ={<Login/>}></Route>
          <Route path ="/habit" element ={<ProtecteRoute><Navbar/><Habit/></ProtecteRoute>}></Route>
        </Routes>
      </BrowserRouter>
    </>
  )
}

export default App