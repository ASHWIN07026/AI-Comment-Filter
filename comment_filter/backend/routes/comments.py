"""Routes for comment filtering"""

from flask import Blueprint, request, jsonify
from models.toxic_detector import detector
from utils.ml_pipeline import analyze_comment
import json
from datetime import datetime

comments_bp = Blueprint('comments', __name__, url_prefix='/api/comments')

# In-memory storage (replace with database in production)
comments_store = []

@comments_bp.route('/filter', methods=['POST'])
def filter_comment():
    """
    Filter a single comment for toxic content
    
    Request:
    {
        "text": "comment text",
        "user_id": "optional_user_id",
        "post_id": "optional_post_id"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'Text field required'}), 400
        
        text = data['text']
        
        # Get ML prediction
        ml_score = detector.predict(text)
        
        # Analyze comment
        analysis = analyze_comment(text, ml_score)
        
        # Store comment
        comment_record = {
            'id': len(comments_store) + 1,
            'text': text,
            'user_id': data.get('user_id', 'anonymous'),
            'post_id': data.get('post_id'),
            'timestamp': datetime.utcnow().isoformat(),
            'is_toxic': analysis['is_toxic'],
            'confidence': analysis['confidence'],
            'toxicity_level': analysis['toxicity_level'],
            'status': 'approved' if not analysis['is_toxic'] else 'pending_review'
        }
        comments_store.append(comment_record)
        
        return jsonify({
            'id': comment_record['id'],
            'is_toxic': analysis['is_toxic'],
            'confidence': round(analysis['confidence'], 3),
            'toxicity_level': analysis['toxicity_level'],
            'status': comment_record['status'],
            'message': 'Comment appears appropriate' if not analysis['is_toxic'] else 'Comment flagged for review'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@comments_bp.route('/batch-filter', methods=['POST'])
def batch_filter_comments():
    """Filter multiple comments at once"""
    try:
        data = request.get_json()
        
        if not data or 'comments' not in data:
            return jsonify({'error': 'Comments array required'}), 400
        
        comments = data['comments']
        results = []
        
        for comment in comments:
            if isinstance(comment, str):
                text = comment
            else:
                text = comment.get('text', '')
            
            ml_score = detector.predict(text)
            analysis = analyze_comment(text, ml_score)
            
            results.append({
                'text': text,
                'is_toxic': analysis['is_toxic'],
                'confidence': round(analysis['confidence'], 3),
                'toxicity_level': analysis['toxicity_level']
            })
        
        return jsonify({
            'total': len(results),
            'toxic': sum(1 for r in results if r['is_toxic']),
            'safe': sum(1 for r in results if not r['is_toxic']),
            'results': results
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@comments_bp.route('/history', methods=['GET'])
def get_comment_history():
    """Get comment filtering history"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        filter_status = request.args.get('status')  # 'approved', 'pending_review', 'rejected'
        
        # Filter comments
        filtered = comments_store
        if filter_status:
            filtered = [c for c in comments_store if c['status'] == filter_status]
        
        # Sort by timestamp (newest first)
        filtered = sorted(filtered, key=lambda x: x['timestamp'], reverse=True)
        
        # Paginate
        start = (page - 1) * per_page
        end = start + per_page
        paginated = filtered[start:end]
        
        return jsonify({
            'total': len(filtered),
            'page': page,
            'per_page': per_page,
            'comments': paginated
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@comments_bp.route('/<int:comment_id>', methods=['GET'])
def get_comment(comment_id):
    """Get a specific comment"""
    comment = next((c for c in comments_store if c['id'] == comment_id), None)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    return jsonify(comment), 200


@comments_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get filtering statistics"""
    total = len(comments_store)
    toxic = sum(1 for c in comments_store if c['is_toxic'])
    safe = total - toxic
    
    by_level = {
        'safe': sum(1 for c in comments_store if c['toxicity_level'] == 'safe'),
        'moderate': sum(1 for c in comments_store if c['toxicity_level'] == 'moderate'),
        'high': sum(1 for c in comments_store if c['toxicity_level'] == 'high')
    }
    
    return jsonify({
        'total_comments': total,
        'toxic_count': toxic,
        'safe_count': safe,
        'toxic_percentage': (toxic / max(total, 1)) * 100,
        'by_toxicity_level': by_level
    }), 200
