"""
AI-Powered Real-Time Comment Filter
Main Flask Application
"""

from flask import Flask, render_template, send_from_directory, jsonify
from flask_cors import CORS
from config import Config
from routes.comments import comments_bp
from routes.admin import admin_bp
import os
import sys

# Get absolute paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(os.path.dirname(BASE_DIR), 'frontend')

def create_app():
    """Application factory"""
    app = Flask(__name__, 
                template_folder=FRONTEND_DIR,
                static_folder=FRONTEND_DIR,
                static_url_path='')
    
    # Config
    app.config.from_object(Config)
    
    # CORS - Allow all origins for development
    CORS(app, 
         origins='*',
         allow_headers=['Content-Type', 'Authorization'],
         methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
         supports_credentials=False)
    
    # Register blueprints
    app.register_blueprint(comments_bp)
    app.register_blueprint(admin_bp)
    
    # Home routes
    @app.route('/')
    def index():
        """Serve main app"""
        return send_from_directory(FRONTEND_DIR, 'index.html')
    
    @app.route('/admin')
    def admin_dashboard():
        """Serve admin panel"""
        return send_from_directory(FRONTEND_DIR, 'admin.html')
    
    # Static files
    @app.route('/css/<path:filename>')
    def serve_css(filename):
        return send_from_directory(os.path.join(FRONTEND_DIR, 'css'), filename)
    
    @app.route('/js/<path:filename>')
    def serve_js(filename):
        return send_from_directory(os.path.join(FRONTEND_DIR, 'js'), filename)
    
    # Health check
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({'status': 'healthy', 'message': 'Comment Filter API is running'}), 200
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Not found'}), 404
    
    @app.errorhandler(500)
    def server_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=Config.DEBUG, host='0.0.0.0', port=5000)
