from flask import Blueprint, render_template

bp = Blueprint('example_2', __name__)

@bp.route('/example-2-dynamic-html')
def dynamic_html():
    # demonstrate dynamic content generation
    items = [f"Paragraphe {i}" for i in range(1, 5)]
    return render_template('loop.html', items=items)
