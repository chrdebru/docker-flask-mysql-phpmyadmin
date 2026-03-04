"""Routes package - imports and registers all blueprints"""

from . import main
from . import example_1_basic_html
from . import example_2_dynamic_html
from . import example_3_form_handling
from . import example_4_retrieve_from_db
from . import example_5_transaction_mgmt

def register_blueprints(app):
    """Register all route blueprints with the Flask app"""
    app.register_blueprint(main.bp)
    app.register_blueprint(example_1_basic_html.bp)
    app.register_blueprint(example_2_dynamic_html.bp)
    app.register_blueprint(example_3_form_handling.bp)
    app.register_blueprint(example_4_retrieve_from_db.bp)
    app.register_blueprint(example_5_transaction_mgmt.bp)
