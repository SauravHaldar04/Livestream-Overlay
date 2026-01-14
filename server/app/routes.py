from flask import Blueprint, jsonify, request
from bson import ObjectId
from app.db import get_overlays_collection, get_rtsp_url, set_rtsp_url

bp = Blueprint('routes', __name__)
overlays = get_overlays_collection()

@bp.route('/overlays', methods=['GET'])
def get_overlays():
    """Get all overlays."""
    try:
        overlay_list = list(overlays.find())
        # Convert ObjectId to string for JSON serialization
        for overlay in overlay_list:
            overlay['_id'] = str(overlay['_id'])
        return jsonify(overlay_list), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/overlays', methods=['POST'])
def create_overlay():
    """Create a new overlay."""
    try:
        data = request.json
        
        # Validate required fields
        if 'type' not in data or 'content' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        overlay = {
            'type': data['type'],
            'content': data['content'],
            'position': data.get('position', {'x': 0, 'y': 0}),
            'size': data.get('size', {'width': 200, 'height': 100})
        }
        
        result = overlays.insert_one(overlay)
        overlay['_id'] = str(result.inserted_id)
        
        return jsonify(overlay), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/overlays/<overlay_id>', methods=['PUT'])
def update_overlay(overlay_id):
    """Update an existing overlay."""
    try:
        data = request.json
        
        # Remove _id from update data if present
        data.pop('_id', None)
        
        result = overlays.update_one(
            {'_id': ObjectId(overlay_id)},
            {'$set': data}
        )
        
        if result.matched_count == 0:
            return jsonify({'error': 'Overlay not found'}), 404
        
        return jsonify({'message': 'Overlay updated successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/overlays/<overlay_id>', methods=['DELETE'])
def delete_overlay(overlay_id):
    """Delete an overlay."""
    try:
        result = overlays.delete_one({'_id': ObjectId(overlay_id)})
        
        if result.deleted_count == 0:
            return jsonify({'error': 'Overlay not found'}), 404
        
        return jsonify({'message': 'Overlay deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/settings/rtsp', methods=['GET'])
def get_rtsp_settings():
    """Get the current RTSP URL."""
    try:
        url = get_rtsp_url()
        return jsonify({'rtsp_url': url}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/settings/rtsp', methods=['POST'])
def update_rtsp_settings():
    """Update the RTSP URL."""
    try:
        data = request.json
        if 'rtsp_url' not in data:
            return jsonify({'error': 'Missing rtsp_url field'}), 400
        
        set_rtsp_url(data['rtsp_url'])
        return jsonify({'message': 'RTSP URL updated successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
