from flask import jsonify
from user_model import get_users


def register_routes(app):
    @app.route('/api/users')
    def users():
        return jsonify(get_users())
