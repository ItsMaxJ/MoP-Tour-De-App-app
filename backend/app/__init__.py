from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate

from .config import Config
from .extensions import db
from .routes import product_bp, stops_bp, lines_bp
from .seed_stops import seedStops
from .seed_lines import seedLines


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    # Allow a frontend dev server on another port (e.g. localhost:3000) to call the API.
    CORS(app)

    app.register_blueprint(product_bp, url_prefix="/api/product")
    app.register_blueprint(stops_bp, url_prefix="/api/v1/stops")
    app.register_blueprint(lines_bp, url_prefix="/api/v1/lines")

    Migrate(app, db)

    @app.cli.command("seed")
    def seed_command():
        hardId_to_db_id, db_id_to_name = seedStops()
        seedLines(hardId_to_db_id, db_id_to_name)

    return app
