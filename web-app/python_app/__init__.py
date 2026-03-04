from flask import Flask
import os
import pymysql

connection = None

def create_app():
    app = Flask(__name__)

    # initialize database connection
    global connection
    host = os.environ.get('MYSQL_HOST', 'localhost')
    user = os.environ.get('MYSQL_USER', 'user')
    password = os.environ.get('MYSQL_PASSWORD', 'password')
    database = os.environ.get('MYSQL_DATABASE', 'testdb')

    connection = pymysql.connect(
        host=host,
        user=user,
        password=password,
        database=database
    )

    # ensure sample table exists
    with connection.cursor() as cursor:
        cursor.execute("CREATE TABLE IF NOT EXISTS sample (id INT AUTO_INCREMENT PRIMARY KEY, data VARCHAR(255))")
        connection.commit()

    from . import routes
    routes.register_blueprints(app)

    return app
