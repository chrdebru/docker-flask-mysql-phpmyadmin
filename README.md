# Docker MySQL + phpMyAdmin + Flask Application

A complete Docker-based educational stack featuring MySQL, phpMyAdmin, and a Python Flask web application with interactive examples for learning database concepts.

## Quick Start

```bash
docker-compose up --build
```

Then access:
- **Flask App**: http://localhost:5000
- **phpMyAdmin**: http://localhost:8080 (root / example)

## Project Structure

```
.
├── docker-compose.yml          # Container orchestration
├── .gitignore                  # Git ignore rules
├── README.md
├── dump/                       # Database initialization scripts
│   └── dump.sql               # SQL schema and data
└── web-app/                   # Flask application
    ├── Dockerfile
    ├── requirements.txt
    ├── .dockerignore
    └── python_app/
        ├── __init__.py        # App factory
        ├── __main__.py        # Entry point
        ├── templates/         # Jinja2 templates
        │   ├── index.html
        │   ├── basic.html
        │   ├── loop.html
        │   ├── form.html
        │   ├── retrieve.html
        │   └── departments.html
        └── routes/            # Flask blueprints
            ├── __init__.py
            ├── main.py                              # Landing page
            ├── example_1_basic_html.py             # Static HTML
            ├── example_2_dynamic_html.py           # Loops & templating
            ├── example_3_form_handling.py          # Form POST handling
            ├── example_4_retrieve_from_db.py       # JOIN queries & LIKE search
            └── example_5_transaction_mgmt.py       # Transactions & rollback
```

## Services

### MySQL Database
- **Image**: mysql:8.0
- **Port**: 3306
- **Credentials**: root / example
- **Database**: testdb (user / password)
- **Initialization**: Scripts in `dump/` folder auto-execute on first run

### phpMyAdmin
- **Port**: 8080
- **Access**: http://localhost:8080
- Manage your MySQL database via web interface

### Flask Web Application
- **Port**: 5000
- **Runtime**: Python 3.11
- **Framework**: Flask
- **Database Driver**: pymysql + cryptography

## Educational Examples

The Flask application includes 5 progressive examples:

### Example 1: Basic HTML
- **Route**: `/example-1-basic-html`
- **Concept**: Static HTML rendering

### Example 2: Dynamic HTML
- **Route**: `/example-2-dynamic-html`
- **Concept**: Jinja2 templating with loops

### Example 3: Form Handling
- **Route**: `/example-3-form-handling`
- **Concept**: POST form processing, data extraction

### Example 4: Database Retrieval with JOIN
- **Route**: `/example-4-retrieve-from-db`
- **Concepts**: 
  - SQL JOIN (employee + department)
  - LIKE search with WHERE clause
  - Query parameters (GET)

### Example 5: Transaction Management
- **Route**: `/example-5-transaction-mgmt`
- **Concepts**:
  - Database transactions
  - COMMIT on success
  - ROLLBACK on failure
  - Atomic operations

## Database Schema

Pre-loaded tables:
- **department** (DNO, DNAME, MGR_ID, MGR_START)
- **employee** (EMP_ID, FNAME, LNAME, BDATE, ADDRESS, SALARY, DEPT_NO)

## Adding New Examples

1. Create a new route file in `web-app/python_app/routes/example_X_*.py`:
   ```python
   from flask import Blueprint, render_template
   
   bp = Blueprint('example_x', __name__)
   
   @bp.route('/example-X-name')
   def route_name():
       return render_template('example_x.html')
   ```

2. Create corresponding template in `web-app/python_app/templates/example_x.html`

3. Register blueprint in `web-app/python_app/routes/__init__.py`:
   ```python
   from . import example_x_name
   # ... in register_blueprints():
   app.register_blueprint(example_x_name.bp)
   ```

4. Rebuild and restart:
   ```bash
   docker-compose up --build
   ```

## Troubleshooting

**"Table doesn't exist" error:**
- Ensure `dump/dump.sql` has `USE testdb;` as first statement
- Run `docker-compose down -v && docker-compose up --build`

**Port already in use:**
- Change ports in `docker-compose.yml`
- Example: `"3307:3306"` for MySQL, `"8081:80"` for phpMyAdmin

**Database not initialized:**
- Check logs: `docker-compose logs db`
- Verify `dump/` folder files are present

## Requirements

- Docker & Docker Compose
- No local Python needed (fully containerized)

## License

Educational project

