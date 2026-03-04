from flask import Blueprint

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    from flask import render_template
    return render_template('index.html')
