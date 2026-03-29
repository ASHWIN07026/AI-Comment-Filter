"""Admin routes for moderation"""

from flask import Blueprint, request, jsonify
from functools import wraps
from config import Config
from datetime import datetime
import json

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

# Simple in-memory store for moderation actions
moderation_actions = []

def admin_required(f):
    """Decorator to require admin authentication"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth = request.authorization
        
        if not auth or auth.username != Config.ADMIN_USERNAME or auth.password != Config.ADMIN_PASSWORD:
            return jsonify({'error': 'Unauthorized'}), 401
        
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/login', methods=['POST'])
def login():
    """Admin login endpoint"""
    try:
        data = request.get_json()
        
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({'error': 'Username and password required'}), 400
        
        username = data['username']
        password = data['password']
        
        if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'token': 'admin-token-123'  # In production, use JWT
            }), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@admin_bp.route('/moderate/<int:comment_id>', methods=['POST'])
@admin_required
def moderate_comment(comment_id):
    """
    Moderate a comment (approve/reject/flag)
    
    Request:
    {
        "action": "approve|reject|flag",
        "reason": "optional reason"
    }
    """
    try:
        data = request.get_json()
        action = data.get('action', 'flag')
        reason = data.get('reason', '')
        
        if action not in ['approve', 'reject', 'flag']:
            return jsonify({'error': 'Invalid action'}), 400
        
        # Record moderation action
        moderation_actions.append({
            'comment_id': comment_id,
            'action': action,
            'reason': reason,
            'timestamp': str(datetime.utcnow())
        })
        
        return jsonify({
            'success': True,
            'message': f'Comment {action}ed successfully'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@admin_bp.route('/pending-review', methods=['GET'])
@admin_required
def get_pending_comments():
    """Get comments pending review"""
    from routes.comments import comments_store
    
    pending = [c for c in comments_store if c['status'] == 'pending_review']
    
    # Sort by confidence (highest confidence toxic comments first)
    pending = sorted(pending, key=lambda x: x['confidence'], reverse=True)
    
    limit = request.args.get('limit', 50, type=int)
    
    return jsonify({
        'total_pending': len(pending),
        'comments': pending[:limit]
    }), 200


@admin_bp.route('/analytics', methods=['GET'])
@admin_required
def get_analytics():
    """Get admin analytics dashboard"""
    from routes.comments import comments_store
    
    total = len(comments_store)
    toxic = sum(1 for c in comments_store if c['is_toxic'])
    
    avg_confidence = sum(c['confidence'] for c in comments_store) / max(total, 1) if total > 0 else 0
    
    by_status = {}
    for status in ['approved', 'pending_review', 'rejected']:
        by_status[status] = sum(1 for c in comments_store if c['status'] == status)
    
    moderation_rate = len(moderation_actions)
    
    return jsonify({
        'total_comments': total,
        'toxic_count': toxic,
        'safe_count': total - toxic,
        'average_confidence': round(avg_confidence, 3),
        'by_status': by_status,
        'moderation_actions_count': moderation_rate,
        'model_accuracy_estimate': 'not_trained'  # Calculate based on actual validation
    }), 200


@admin_bp.route('/train-model', methods=['POST'])
@admin_required
def train_model():
    """Trigger model retraining"""
    try:
        data = request.get_json()
        
        if not data or 'training_data' not in data:
            return jsonify({'error': 'Training data required'}), 400
        
        from backend.models.toxic_detector import detector
        
        training_data = data['training_data']
        texts = [item['text'] for item in training_data]
        labels = [item['label'] for item in training_data]  # 1 for toxic, 0 for safe
        
        # Train the model
        detector.train(texts, labels)
        
        return jsonify({
            'success': True,
            'message': 'Model trained successfully',
            'samples_trained': len(texts)
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@admin_bp.route('/moderation-log', methods=['GET'])
@admin_required
def get_moderation_log():
    """Get moderation action log"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 50, type=int)
    
    sorted_actions = sorted(moderation_actions, key=lambda x: x['timestamp'], reverse=True)
    
    start = (page - 1) * per_page
    end = start + per_page
    
    return jsonify({
        'total': len(moderation_actions),
        'page': page,
        'per_page': per_page,
        'actions': sorted_actions[start:end]
    }), 200
