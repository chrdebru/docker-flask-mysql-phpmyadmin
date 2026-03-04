from flask import Blueprint, render_template, request

bp = Blueprint('example_4', __name__)

@bp.route('/example-4-retrieve-from-db', methods=['GET', 'POST'])
def retrieve_from_db():
    # retrieve and display employee data joined with department
    from .. import connection
    employees = []
    search_query = ""
    try:
        cursor = connection.cursor()
        
        # Get search parameter if provided
        search_query = request.args.get('search', '') or request.form.get('search', '')
        
        # Build query with JOIN and optional search filter
        if search_query:
            query = """
                SELECT e.EMP_ID, e.FNAME, e.LNAME, d.DNAME
                FROM employee e
                JOIN department d ON e.DEPT_NO = d.DNO
                WHERE e.FNAME LIKE %s
                ORDER BY e.FNAME
            """
            cursor.execute(query, (f"%{search_query}%",))
        else:
            query = """
                SELECT e.EMP_ID, e.FNAME, e.LNAME, d.DNAME
                FROM employee e
                JOIN department d ON e.DEPT_NO = d.DNO
                ORDER BY e.FNAME
            """
            cursor.execute(query)
        
        employees = cursor.fetchall()
        cursor.close()
        
        if search_query and not employees:
            msg = f"<p style='color: orange;'>Aucun employé trouvé avec '{search_query}'</p>"
        elif search_query:
            msg = f"<p style='color: green;'>{len(employees)} employé(s) trouvé(s) pour '{search_query}'</p>"
        else:
            msg = None
            
    except Exception as e:
        return render_template('retrieve.html', employees=[], search_query=search_query, msg=f"<p style='color: red;'>Erreur : {str(e)}</p>")
    
    return render_template('retrieve.html', employees=employees, search_query=search_query, msg=msg)
