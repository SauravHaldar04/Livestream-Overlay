from flask import Flask
from flask_cors import CORS
from flask_sock import Sock

def create_app():
    app = Flask(__name__)
    CORS(app)
    sock = Sock(app)
    
    # Import routes
    from app import routes, sockets
    
    # Register blueprints
    app.register_blueprint(routes.bp)
    
    # Register WebSocket routes
    sockets.register_socket_routes(sock)
    
    return app
