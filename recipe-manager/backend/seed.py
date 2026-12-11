from app import app
from models import db, User, Recipe, Ingredient, RecipeIngredient, Tag, RecipeTag

with app.app_context():
    # Add sample users
    user1 = User(name="Meera", email="meera@example.com")
    db.session.add(user1)

    # Add sample recipes
    recipe1 = Recipe(
        title="Spaghetti Carbonara",
        cuisine="Italian",
        prep_time=10,
        cook_time=20,
        servings=4,
        calories=600,
        instructions="Boil pasta. Fry pancetta. Mix eggs and cheese. Combine all."
    )
    recipe2 = Recipe(
        title="Chicken Tikka Masala",
        cuisine="Indian",
        prep_time=20,
        cook_time=40,
        servings=4,
        calories=450,
        instructions="Marinate chicken. Cook in tomato cream sauce with spices."
    )
    recipe3 = Recipe(
        title="Avocado Toast",
        cuisine="American",
        prep_time=5,
        cook_time=5,
        servings=1,
        calories=300,
        instructions="Toast bread. Mash avocado. Season and top with eggs."
    )
    db.session.add_all([recipe1, recipe2, recipe3])

    # Add sample tags
    tag1 = Tag(name="vegetarian")
    tag2 = Tag(name="quick")
    tag3 = Tag(name="spicy")
    db.session.add_all([tag1, tag2, tag3])

    # Add sample ingredients
    ing1 = Ingredient(name="Spaghetti", unit="g")
    ing2 = Ingredient(name="Eggs", unit="")
    ing3 = Ingredient(name="Chicken", unit="g")
    ing4 = Ingredient(name="Avocado", unit="")
    db.session.add_all([ing1, ing2, ing3, ing4])

    db.session.commit()
    print("Seed data added successfully!")