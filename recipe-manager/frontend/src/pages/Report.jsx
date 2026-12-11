import { useState, useEffect } from "react"

const API = "http://127.0.0.1:5000"

export default function Report() {
  const [filters, setFilters] = useState({ cuisine: "", max_calories: "", max_prep_time: "" })
  const [results, setResults] = useState(null)
  const [cuisines, setCuisines] = useState([])

  useEffect(() => {
    fetchReport()
    fetch(`${API}/cuisines`)
      .then(res => res.json())
      .then(data => setCuisines(data))
  }, [])

  const fetchReport = () => {
    const params = new URLSearchParams()
    if (filters.cuisine) params.append("cuisine", filters.cuisine)
    if (filters.max_calories) params.append("max_calories", filters.max_calories)
    if (filters.max_prep_time) params.append("max_prep_time", filters.max_prep_time)

    fetch(`${API}/report?${params}`)
      .then(res => res.json())
      .then(data => setResults(data))
  }

  const handleChange = (e) => {
    setFilters({ ...filters, [e.target.name]: e.target.value })
  }

  return (
    <div style={{ padding: "2rem" }}>
      <h1>Recipe Report</h1>

      {/* Filters */}
      <div style={{ display: "grid", gap: "0.5rem", maxWidth: "400px", marginBottom: "2rem" }}>
        <h2>Filter Recipes</h2>
        <select name="cuisine" value={filters.cuisine} onChange={handleChange} style={{ padding: "0.3rem" }}>
          <option value="">All Cuisines</option>
          {cuisines.map(c => (
            <option key={c} value={c}>{c}</option>
          ))}
        </select>
        <input name="max_calories" placeholder="Max Calories" value={filters.max_calories} onChange={handleChange} />
        <input name="max_prep_time" placeholder="Max Prep Time (mins)" value={filters.max_prep_time} onChange={handleChange} />
        <button onClick={fetchReport}>Generate Report</button>
      </div>

      {/* Stats */}
      {results && (
        <>
          <div style={{ background: "#f0f0f0", padding: "1rem", marginBottom: "2rem", maxWidth: "400px", borderRadius: "8px", color: "black" }}>
            <h2>Statistics</h2>
            <p>Total Recipes: <strong>{results.stats.total}</strong></p>
            <p>Avg Calories: <strong>{results.stats.avg_calories}</strong></p>
            <p>Avg Prep Time: <strong>{results.stats.avg_prep_time} mins</strong></p>
            <p>Avg Cook Time: <strong>{results.stats.avg_cook_time} mins</strong></p>
          </div>

          {/* Recipe List */}
          <h2>Matching Recipes ({results.recipes.length})</h2>
          {results.recipes.length === 0 && <p>No recipes match your filters.</p>}
          {results.recipes.map(r => (
            <div key={r.recipe_id} style={{ border: "1px solid #ccc", padding: "1rem", marginBottom: "1rem", maxWidth: "500px", borderRadius: "8px" }}>
              <h3>{r.title}</h3>
              <p>Cuisine: {r.cuisine} | Prep: {r.prep_time} mins | Cook: {r.cook_time} mins</p>
              <p>Servings: {r.servings} | Calories: {r.calories}</p>
            </div>
          ))}
        </>
      )}
    </div>
  )
}