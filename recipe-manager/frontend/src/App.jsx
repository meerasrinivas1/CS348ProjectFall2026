import { BrowserRouter, Routes, Route, Link } from "react-router-dom"
import RecipeForm from "./pages/RecipeForm"
import Report from "./pages/Report"

function App() {
  return (
    <BrowserRouter>
      <nav style={{ padding: "1rem", background: "#333", color: "white" }}>
        <Link to="/" style={{ color: "white", marginRight: "1rem" }}>Recipes</Link>
        <Link to="/report" style={{ color: "white" }}>Report</Link>
      </nav>
      <Routes>
        <Route path="/" element={<RecipeForm />} />
        <Route path="/report" element={<Report />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App