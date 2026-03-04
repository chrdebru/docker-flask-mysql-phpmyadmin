from flask import Blueprint, render_template, request
from .. import connection
import random

bp = Blueprint('example_5', __name__)

@bp.route('/example-5-transaction-mgmt', methods=['GET', 'POST'])
def transaction_mgmt():
    # demonstrate database transactions with random insertions
    msg = None
    cursor = connection.cursor()
    # fetch current departments
    cursor.execute("SELECT DNO, DNAME FROM department")
    departments = cursor.fetchall()
    cursor.close()

    if request.method == 'POST' and request.form.get('action') == 'exemple':
        try:
            connection.autocommit(False)
            cursor = connection.cursor()
            attempted_inserts = []
            
            for i in range(3):
                randomID = random.randint(5, 15)
                randomNAME = f"Departement {randomID}"
                sql_statement = f"INSERT INTO department(DNO,DNAME) VALUES ({randomID}, '{randomNAME}')"
                attempted_inserts.append(sql_statement)
                msg_line = f"<p>Attempting: {sql_statement}</p>"
                msg = (msg or "") + msg_line
                cursor.execute("INSERT INTO department(DNO,DNAME) VALUES (%s,%s)", (randomID, randomNAME))
            
            cursor.execute('SELECT COUNT(*) FROM department')
            count = cursor.fetchone()[0]
            msg += f"<p><strong>Toutes les insertions ont réussi !</strong> Nombre total de départements maintenant : {count}</p>"
            connection.commit()
            cursor.close()
            # Refresh departments list after commit
            cursor = connection.cursor()
            cursor.execute("SELECT DNO, DNAME FROM department")
            departments = cursor.fetchall()
            cursor.close()
        except Exception as e:
            connection.rollback()
            msg = f"<p style='color: red;'><strong>Erreur survenue - Annulation de tous les changements !</strong></p>"
            msg += "<p style='color: red;'>Instructions SQL tentées qui ont été annulées :</p>"
            for sql in attempted_inserts:
                msg += f"<p style='color: red;'>- {sql}</p>"
            msg += f"<p style='color: red;'><strong>Raison de l'annulation :</strong> {str(e)}</p>"
        finally:
            connection.autocommit(True)

    return render_template('departments.html', departments=departments, msg=msg)
