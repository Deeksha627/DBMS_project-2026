from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from app import db, bcrypt
from models.user import User
from models.models import Admin

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    data = request.get_json() or request.form
    email = data.get('email')
    password = data.get('password')
    role = data.get('role', 'user')

    if role == 'admin':
        admin = Admin.query.filter_by(email=email).first()
        if admin and bcrypt.check_password_hash(admin.password, password):
            session['admin_id'] = admin.admin_id
            session['is_admin'] = True
            return jsonify({'success': True, 'redirect': '/admin/dashboard', 'role': 'admin'})
        return jsonify({'success': False, 'message': 'Invalid admin credentials'}), 401

    user = User.query.filter_by(email=email).first()
    if user and bcrypt.check_password_hash(user.password, password):
        login_user(user)
        return jsonify({'success': True, 'redirect': '/user/dashboard', 'role': 'user',
                        'user': user.to_dict()})
    return jsonify({'success': False, 'message': 'Invalid email or password'}), 401


@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'GET':
        return render_template('signup.html')

    data = request.get_json() or request.form
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    phone = data.get('phone')
    address = data.get('address')

    if User.query.filter_by(email=email).first():
        return jsonify({'success': False, 'message': 'Email already registered'}), 400

    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    user = User(name=name, email=email, password=hashed_pw,
                phone=phone, address=address)
    db.session.add(user)
    db.session.commit()

    login_user(user)
    return jsonify({'success': True, 'redirect': '/user/dashboard',
                    'user': user.to_dict()})


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    session.clear()
    return redirect(url_for('index'))


@auth_bp.route('/profile', methods=['GET', 'PUT'])
@login_required
def profile():
    if request.method == 'GET':
        return jsonify(current_user.to_dict())

    data = request.get_json()
    if 'name' in data:
        current_user.name = data['name']
    if 'phone' in data:
        current_user.phone = data['phone']
    if 'address' in data:
        current_user.address = data['address']
    db.session.commit()
    return jsonify({'success': True, 'user': current_user.to_dict()})


@auth_bp.route('/wishlist', methods=['GET', 'POST', 'DELETE'])
@login_required
def wishlist():
    if request.method == 'GET':
        return jsonify({'wishlist': current_user.wishlist or []})

    data = request.get_json()
    item = data.get('item')  # {'type': 'hotel', 'id': 1}
    wl = current_user.wishlist or []

    if request.method == 'POST':
        if item not in wl:
            wl.append(item)
            current_user.wishlist = wl
            db.session.commit()
        return jsonify({'success': True, 'wishlist': wl})

    if request.method == 'DELETE':
        wl = [i for i in wl if i != item]
        current_user.wishlist = wl
        db.session.commit()
        return jsonify({'success': True, 'wishlist': wl})
