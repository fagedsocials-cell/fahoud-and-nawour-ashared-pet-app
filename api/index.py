
from flask import Flask, send_from_directory
from vercel_wsgi import handle_wsgi_app

app = Flask(__name__, static_folder='../public')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(app.static_folder, path)

# Vercel handler
def handler(environ, start_response):
    return handle_wsgi_app(app, environ, start_response)
