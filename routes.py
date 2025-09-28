from flask import Blueprint, jsonify, request

bp = Blueprint('api', __name__)

@bp.get('/health')
def health():
    return jsonify(status='ok'), 200

@bp.post('/echo')
def echo():
    data = request.get_json(silent=True) or {}
    message = data.get('message', '')
    return jsonify(echo=message), 200
