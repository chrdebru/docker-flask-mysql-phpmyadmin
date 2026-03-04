from flask import Blueprint, render_template, request

bp = Blueprint('example_3', __name__)

@bp.route('/example-3-form-handling', methods=['GET', 'POST'])
def form_handling():
    result = None
    if request.method == 'POST':
        if 'nom' in request.form:
            nom = request.form['nom']
            prenom = request.form.get('prenom', '')
            result = f"Vous avez écrit {nom} {prenom}"
        elif 'liste' in request.form:
            selection = request.form['liste']
            result = f"Vous avez écrit nom_{selection}"
    return render_template('form.html', result=result)
