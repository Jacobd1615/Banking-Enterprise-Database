from flask import Flask
from .extensions import ma, limiter, cache
from .models import db
from .blueprints.customer import customer_bp
from .blueprints.staff import staff_bp
from .blueprints.manager import manager_bp
from .blueprints.loan import loan_bp
from .blueprints.transaction import transaction_bp
from .blueprints.seeding import seeding_bp
from .blueprints.ai import ai_bp

SWAGGER_URL = "/api/docs"
API_URL = "/static/swagger.yaml?v=1.0.0"

def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(f"config.{config_name}")
    
    ma.init_app(app)
    db.init_app(app)
    limiter.init_app(app)
    cache.init_app(app)
    
    app.register_blueprint(customer_bp, url_prefix="/customers")
    app.register_blueprint(staff_bp, url_prefix="/staffs")
    app.register_blueprint(manager_bp, url_prefix="/managers")
    app.register_blueprint(loan_bp, url_prefix="/loans")
    app.register_blueprint(transaction_bp, url_prefix="/transactions")
    app.register_blueprint(seeding_bp, url_prefix="/seedings")
    app.register_blueprint(ai_bp, url_prefix="/ai")
    
    
    return app

    