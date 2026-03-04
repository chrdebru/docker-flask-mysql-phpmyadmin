from flask import Blueprint, render_template

bp = Blueprint('example_1', __name__)

@bp.route('/example-1-basic-html')
def basic_html():
    return render_template('basic.html')
