from flask import Blueprint, request, jsonify
from models import db
from sqlalchemy import text

recipes_bp = Blueprint('recipes', __name__)

# GET all recipes
@recipes_bp.route('/recipes', methods=['GET'])
def get_recipes():
    result = db.session.execute(text("SELECT * FROM recipes"))
    recipes = [dict(row._mapping) for row in result]
    return jsonify(recipes)

# GET single recipe
@recipes_bp.route('/recipes/<int:id>', methods=['GET'])
def get_recipe(id):
    result = db.session.execute(text("SELECT * FROM recipes WHERE recipe_id = :id"), {"id": id})
    row = result.fetchone()
    if not row:
        return jsonify({'error': 'Recipe not found'}), 404
    return jsonify(dict(row._mapping))

# POST - add new recipe
@recipes_bp.route('/recipes', methods=['POST'])
def add_recipe():
    data = request.json
    try:
        with db.session.begin():
            result = db.session.execute(text("""
                INSERT INTO recipes (title, cuisine, prep_time, cook_time, servings, calories, instructions)
                VALUES (:title, :cuisine, :prep_time, :cook_time, :servings, :calories, :instructions)
                RETURNING recipe_id
            """), {
                'title': data['title'],
                'cuisine': data.get('cuisine'),
                'prep_time': data.get('prep_time'),
                'cook_time': data.get('cook_time'),
                'servings': data.get('servings'),
                'calories': data.get('calories'),
                'instructions': data.get('instructions')
            })
            new_id = result.fetchone()[0]
        return jsonify({'message': 'Recipe added!', 'recipe_id': new_id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# PUT - edit recipe
@recipes_bp.route('/recipes/<int:id>', methods=['PUT'])
def update_recipe(id):
    data = request.json
    try:
        with db.session.begin():
            db.session.execute(text("""
                UPDATE recipes
                SET title = :title,
                    cuisine = :cuisine,
                    prep_time = :prep_time,
                    cook_time = :cook_time,
                    servings = :servings,
                    calories = :calories,
                    instructions = :instructions
                WHERE recipe_id = :id
            """), {
                'title': data.get('title'),
                'cuisine': data.get('cuisine'),
                'prep_time': data.get('prep_time'),
                'cook_time': data.get('cook_time'),
                'servings': data.get('servings'),
                'calories': data.get('calories'),
                'instructions': data.get('instructions'),
                'id': id
            })
        return jsonify({'message': 'Recipe updated!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# DELETE - delete recipe
@recipes_bp.route('/recipes/<int:id>', methods=['DELETE'])
def delete_recipe(id):
    try:
        with db.session.begin():
            db.session.execute(text("DELETE FROM recipes WHERE recipe_id = :id"), {"id": id})
        return jsonify({'message': 'Recipe deleted!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500