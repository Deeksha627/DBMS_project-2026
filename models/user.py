from app import db
#from app import login_manager
from flask_login import UserMixin
import json

'''
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))'''


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    profile_pic = db.Column(db.String(255), default='default.png')
    wishlist = db.Column(db.JSON, default=list)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    bookings = db.relationship('Booking', backref='user', lazy=True)
    payments = db.relationship('Payment', backref='user', lazy=True)

    def get_id(self):
        return str(self.user_id)

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'profile_pic': self.profile_pic,
            'wishlist': self.wishlist or [],
            'created_at': str(self.created_at)
        }
