import { useNavigate } from "react-router-dom"

const Navbar = () => {

  const navbar = useNavigate()
  const logout = ()=>{
    localStorage.removeItem("token")
    navbar("/")
  }

  return (
    <>
    <div className="navbar">
        <h1>Habits 100</h1>
        <button onClick={logout}>Logout</button>
    </div>
    </>
  )
}

export default Navbar