import os

from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, nullable=False, default=False)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "completed": self.completed}


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=os.environ.get("DATABASE_URL", "sqlite:///todo.db"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        CORS_ORIGINS=os.environ.get(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173",
        ).split(","),
    )
    if test_config:
        app.config.update(test_config)

    app.config["CORS_ORIGINS"] = [
        origin.strip() for origin in app.config["CORS_ORIGINS"] if origin.strip()
    ]
    os.makedirs(app.instance_path, exist_ok=True)
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})

    with app.app_context():
        db.create_all()

    @app.get("/")
    def api_info():
        return jsonify(
            service="Daymark API",
            endpoints={
                "list_tasks": "GET /api/tasks",
                "create_task": "POST /api/tasks",
                "update_task": "PATCH /api/tasks/<id>",
                "delete_task": "DELETE /api/tasks/<id>",
            },
        )

    @app.get("/api/tasks")
    def list_tasks():
        tasks = Task.query.order_by(Task.completed.asc(), Task.id.desc()).all()
        return jsonify([task.to_dict() for task in tasks])

    @app.post("/api/tasks")
    def add_task():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("title"), str):
            return jsonify(error="A task title is required."), 400

        title = data["title"].strip()
        if not title:
            return jsonify(error="Enter a task before adding it."), 400
        if len(title) > 200:
            return jsonify(error="Tasks must be 200 characters or fewer."), 400

        task = Task(title=title)
        db.session.add(task)
        db.session.commit()
        return jsonify(task.to_dict()), 201

    @app.patch("/api/tasks/<int:task_id>")
    def update_task(task_id):
        task = db.session.get(Task, task_id)
        if task is None:
            return jsonify(error="Task not found."), 404

        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("completed"), bool):
            return jsonify(error="A boolean completed value is required."), 400

        task.completed = data["completed"]
        db.session.commit()
        return jsonify(task.to_dict())

    @app.delete("/api/tasks/<int:task_id>")
    def delete_task(task_id):
        task = db.session.get(Task, task_id)
        if task is None:
            return jsonify(error="Task not found."), 404

        db.session.delete(task)
        db.session.commit()
        return "", 204

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
