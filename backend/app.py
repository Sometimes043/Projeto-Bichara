from flask import Flask
from extensions import db, jwt
from blueprints.tasks.routes import tasks_bp
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    CORS(app)

    db.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(tasks_bp, url_prefix="/tasks")

    with app.app_context():
        from blueprints.tasks.models import Task
        db.create_all()
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
