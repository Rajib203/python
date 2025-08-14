import Home from "./pages/Home";
import About from "./pages/About";
import { BrowserRouter,Routes,Route,Link } from "react-router-dom";
function App()
{
  return(
    <>
    <BrowserRouter>
    <p><Link to="/">Home</Link></p>
    <p><Link to="/about">About us</Link></p>
    <Routes>
        <Route path="/" element={<Home/>}/>
        <Route path="/about" element={<About/>}/>
    </Routes>
    </BrowserRouter>
    </>
  )
}
export default App;