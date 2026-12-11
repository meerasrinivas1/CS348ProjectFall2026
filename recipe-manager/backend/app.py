# from flask import Flask, jsonify
# from flask_cors import CORS

# app = Flask(__name__)
# CORS(app)

# @app.route("/")
# def hello():
#     return jsonify({"message": "Hello World"})

# if __name__ == "__main__":
#     app.run(debug=True, host="0.0.0.0")
from flask import Flask, jsonify
from flask_cors import CORS
from models import db
from recipes import recipes_bp

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://localhost/recipe_manager'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    "isolation_level": "READ COMMITTED"
}
db.init_app(app)

app.register_blueprint(recipes_bp)


from report import report_bp
app.register_blueprint(report_bp)


with app.app_context():
    db.create_all()  # creates all tables automatically

@app.route("/")
def hello():
    return jsonify({"message": "Hello from Recipe Manager!"})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")