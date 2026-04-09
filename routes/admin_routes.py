"""Admin Dashboard Routes"""
from flask import Blueprint, request, jsonify, render_template, session
from functools import wraps
from app import db, bcrypt
from models.models import Flight, Train, Bus, Hotel, Car, Booking, Payment
from sqlalchemy import func

admin_bp = Blueprint('admin', __name__)


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('is_admin'):
            return jsonify({'error': 'Admin access required'}), 403
        return f(*args, **kwargs)
    return decorated


@admin_bp.route('/dashboard')
def dashboard():
    return render_template('admin_dashboard.html')


# ─── Stats ─────────────────────────────────────────────────────────────────────

@admin_bp.route('/stats', methods=['GET'])
@admin_required
def stats():
    total_bookings = Booking.query.count()
    confirmed = Booking.query.filter_by(status='confirmed').count()
    cancelled = Booking.query.filter_by(status='cancelled').count()

    total_revenue = db.session.query(func.sum(Payment.amount))\
        .filter_by(status='success').scalar() or 0

    revenue_by_service = db.session.query(
        Booking.service_type,
        func.sum(Booking.total_price).label('revenue'),
        func.count(Booking.booking_id).label('count')
    ).filter(Booking.payment_status == 'paid')\
     .group_by(Booking.service_type).all()

    return jsonify({
        'total_bookings': total_bookings,
        'confirmed': confirmed,
        'cancelled': cancelled,
        'total_revenue': float(total_revenue),
        'revenue_by_service': [
            {'service': r[0], 'revenue': float(r[1] or 0), 'count': r[2]}
            for r in revenue_by_service
        ]
    })


# ─── CRUD for each service ──────────────────────────────────────────────────────
def make_crud(model, name, id_field):
    @admin_bp.route(f'/{name}s', methods=['GET'], endpoint=f'{name}_list')
    @admin_required
    def list_items():
        items = model.query.all()
        return jsonify({f'{name}s': [i.to_dict() for i in items]})

    @admin_bp.route(f'/{name}s', methods=['POST'], endpoint=f'{name}_create')
    @admin_required
    def create_item():
        data = request.get_json()
        item = model(**data)
        db.session.add(item)
        db.session.commit()
        return jsonify({'success': True, name: item.to_dict()})

    @admin_bp.route(f'/{name}/<int:item_id>', methods=['PUT'], endpoint=f'{name}_update')
    @admin_required
    def update_item(item_id):
        item = model.query.get_or_404(item_id)
        data = request.get_json()
        for key, value in data.items():
            if hasattr(item, key):
                setattr(item, key, value)
        db.session.commit()
        return jsonify({'success': True, name: item.to_dict()})

    @admin_bp.route(f'/{name}/<int:item_id>', methods=['DELETE'], endpoint=f'{name}_delete')
    @admin_required
    def delete_item(item_id):
        item = model.query.get_or_404(item_id)
        db.session.delete(item)
        db.session.commit()
        return jsonify({'success': True, 'message': f'{name} deleted'})
    
    
make_crud(Flight, 'flight', 'flight_id')
make_crud(Train, 'train', 'train_id')
make_crud(Bus, 'bus', 'bus_id')
make_crud(Hotel, 'hotel', 'hotel_id')
make_crud(Car, 'car', 'car_id')


@admin_bp.route('/bookings', methods=['GET'])
@admin_required
def all_bookings():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    status = request.args.get('status')

    query = Booking.query
    if status:
        query = query.filter_by(status=status)
    bookings = query.order_by(Booking.created_at.desc())\
                    .paginate(page=page, per_page=per_page)
    return jsonify({
        'bookings': [b.to_dict() for b in bookings.items],
        'total': bookings.total,
        'pages': bookings.pages,
        'current_page': page
    })
