from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for
from models.user_model import create_user, get_user_by_email, verify_password

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')

    data     = request.get_json() or request.form
    username = data.get('username', '').strip()
    email    = data.get('email', '').strip()
    password = data.get('password', '').strip()

    if not username or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    user = create_user(username, email, password)
    if not user:
        return jsonify({"error": "Username or email already exists"}), 409

    session['user_id']  = user['id']
    session['username'] = user['username']
    return jsonify({"message": "Registration successful", "user": user}), 201


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    data     = request.get_json() or request.form
    email    = data.get('email', '').strip()
    password = data.get('password', '').strip()

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = get_user_by_email(email)
    if not user or not verify_password(password, user['password']):
        return jsonify({"error": "Invalid credentials"}), 401

    session['user_id']  = user['id']
    session['username'] = user['username']
    return jsonify({"message": "Login successful", "username": user['username']}), 200


@auth_bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({"message": "Logged out successfully"}), 200