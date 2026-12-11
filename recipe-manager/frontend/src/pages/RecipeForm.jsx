import { useEffect, useState } from "react"

const API = "http://127.0.0.1:5000"

export default function RecipeForm() {
  const [recipes, setRecipes] = useState([])
  const [form, setForm] = useState({
    title: "", cuisine: "", prep_time: "", cook_time: "",
    servings: "", calories: "", instructions: ""
  })
  const [editingId, setEditingId] = useState(null)

  // Load all recipes
  useEffect(() => { fetchRecipes() }, [])

  const fetchRecipes = () => {
    fetch(`${API}/recipes`)
      .then(res => res.json())
      .then(data => setRecipes(data))
  }

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  // Add or Edit recipe
  const handleSubmit = () => {
    const method = editingId ? "PUT" : "POST"
    const url = editingId ? `${API}/recipes/${editingId}` : `${API}/recipes`
    fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form)
    })
      .then(res => res.json())
      .then(() => {
        fetchRecipes()
        setForm({ title: "", cuisine: "", prep_time: "", cook_time: "",
          servings: "", calories: "", instructions: "" })
        setEditingId(null)
      })
  }

  // Load recipe into form for editing
  const handleEdit = (r) => {
    setForm({
      title: r.title, cuisine: r.cuisine, prep_time: r.prep_time,
      cook_time: r.cook_time, servings: r.servings,
      calories: r.calories, instructions: r.instructions
    })
    setEditingId(r.recipe_id)
  }

  // Delete recipe
  const handleDelete = (id) => {
    fetch(`${API}/recipes/${id}`, { method: "DELETE" })
      .then(() => fetchRecipes())
  }

  return (
    <div style={{ padding: "2rem" }}>
      <h1>Recipe Manager</h1>

      {/* Form */}
      <div style={{ marginBottom: "2rem", display: "grid", gap: "0.5rem", maxWidth: "500px" }}>
        <h2>{editingId ? "Edit Recipe" : "Add Recipe"}</h2>
        <input name="title" placeholder="Title" value={form.title} onChange={handleChange} />
        <input name="cuisine" placeholder="Cuisine" value={form.cuisine} onChange={handleChange} />
        <input name="prep_time" placeholder="Prep Time (mins)" value={form.prep_time} onChange={handleChange} />
        <input name="cook_time" placeholder="Cook Time (mins)" value={form.cook_time} onChange={handleChange} />
        <input name="servings" placeholder="Servings" value={form.servings} onChange={handleChange} />
        <input name="calories" placeholder="Calories" value={form.calories} onChange={handleChange} />
        <textarea name="instructions" placeholder="Instructions" value={form.instructions} onChange={handleChange} />
        <button onClick={handleSubmit}>{editingId ? "Update Recipe" : "Add Recipe"}</button>
        {editingId && <button onClick={() => { setEditingId(null); setForm({ title: "", cuisine: "", prep_time: "", cook_time: "", servings: "", calories: "", instructions: "" }) }}>Cancel</button>}
      </div>

      {/* Recipe List */}
      <h2>All Recipes</h2>
      {recipes.map(r => (
        <div key={r.recipe_id} style={{ border: "1px solid #ccc", padding: "1rem", marginBottom: "1rem", maxWidth: "500px" }}>
          <h3>{r.title}</h3>
          <p>Cuisine: {r.cuisine} | Prep: {r.prep_time} mins | Cook: {r.cook_time} mins</p>
          <p>Servings: {r.servings} | Calories: {r.calories}</p>
          <p>{r.instructions}</p>
          <button onClick={() => handleEdit(r)}>Edit</button>
          <button onClick={() => handleDelete(r.recipe_id)} style={{ marginLeft: "0.5rem", color: "red" }}>Delete</button>
        </div>
      ))}
    </div>
  )
}