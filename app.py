"""
Travel Booking System - Main Flask Application
"""
#import pymysql
#pymysql.install_as_MySQLdb()
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from config import Config

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()



def create_app(config_class=Config):
    app = Flask(__name__,
                template_folder='../frontend/templates',
                static_folder='../frontend/static')
    app.config.from_object(config_class)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    CORS(app)
    from models.user import User   
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    from routes.auth_routes import auth_bp
    from routes.booking_routes import booking_bp
    from routes.payment_routes import payment_bp
    from routes.ai_routes import ai_bp
    from routes.admin_routes import admin_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(booking_bp, url_prefix='/booking')
    app.register_blueprint(payment_bp, url_prefix='/payment')
    app.register_blueprint(ai_bp, url_prefix='/ai')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # Main route
    from flask import render_template
    from flask_login import login_required

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/user/dashboard')
    @login_required
    def user_dashboard():
        return render_template('user_dashboard.html')

    @app.route('/booking/history')
    def booking_history_page():
        return render_template('history.html')

    with app.app_context():
        db.create_all()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)


    '''from flask import render_template as rt2
    from flask_login import login_required as lr2

    @app.route('/user/dashboard')
    def user_dashboard():
        return rt2('user_dashboard.html')'''
