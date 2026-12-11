from flask import Blueprint, request, jsonify
from models import db
from sqlalchemy import text

report_bp = Blueprint('report', __name__)

@report_bp.route('/report', methods=['GET'])
def get_report():
    cuisine = request.args.get('cuisine')
    max_calories = request.args.get('max_calories')
    max_prep_time = request.args.get('max_prep_time')

    # Build dynamic WHERE clause
    filters = []
    params = {}

    if cuisine:
        filters.append("cuisine ILIKE :cuisine")
        params['cuisine'] = f'%{cuisine}%'
    if max_calories:
        filters.append("calories <= :max_calories")
        params['max_calories'] = int(max_calories)
    if max_prep_time:
        filters.append("prep_time <= :max_prep_time")
        params['max_prep_time'] = int(max_prep_time)

    where_clause = "WHERE " + " AND ".join(filters) if filters else ""

    # Get filtered recipes
    recipes_result = db.session.execute(text(f"""
        SELECT recipe_id, title, cuisine, prep_time, cook_time, servings, calories
        FROM recipes
        {where_clause}
    """), params)
    recipes = [dict(row._mapping) for row in recipes_result]

    # Get stats
    stats_result = db.session.execute(text(f"""
        SELECT 
            COUNT(*) as total,
            ROUND(AVG(calories), 1) as avg_calories,
            ROUND(AVG(prep_time), 1) as avg_prep_time,
            ROUND(AVG(cook_time), 1) as avg_cook_time
        FROM recipes
        {where_clause}
    """), params)
    stats = dict(stats_result.fetchone()._mapping)

    return jsonify({'recipes': recipes, 'stats': stats})

@report_bp.route('/cuisines', methods=['GET'])
def get_cuisines():
    result = db.session.execute(text("""
        SELECT DISTINCT cuisine 
        FROM recipes 
        WHERE cuisine IS NOT NULL
        ORDER BY cuisine
    """))
    cuisines = [row[0] for row in result]
    return jsonify(cuisines)