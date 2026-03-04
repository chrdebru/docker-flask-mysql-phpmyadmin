from . import create_app

app = create_app()

if __name__ == '__main__':
    # listen on all interfaces for container, debug mode enables auto-reload on code changes
    app.run(host='0.0.0.0', port=5000, debug=True)
