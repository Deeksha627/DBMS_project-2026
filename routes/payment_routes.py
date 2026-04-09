"""Payment Routes"""
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db, bcrypt
from models.models import Booking, Payment, Flight, Train, Bus, Hotel, Car
import uuid

payment_bp = Blueprint('payment', __name__)


@payment_bp.route('/process', methods=['POST'])
@login_required
def process_payment():
    data = request.get_json()
    booking_id = data.get('booking_id')
    payment_method = data.get('payment_method', 'UPI')
    upi_id = data.get('upi_id')
    card_number = data.get('card_number')

    booking = Booking.query.filter_by(
        booking_id=booking_id, user_id=current_user.user_id).first_or_404()

    # Simulate payment processing
    transaction_id = f"TXN{str(uuid.uuid4()).replace('-', '').upper()[:12]}"

    payment = Payment(
        booking_id=booking_id,
        user_id=current_user.user_id,
        amount=booking.total_price,
        payment_method=payment_method,
        transaction_id=transaction_id,
        status='success'
    )
    booking.payment_status = 'paid'
    booking.status = 'confirmed'

    db.session.add(payment)
    db.session.commit()

    return jsonify({
        'success': True,
        'transaction_id': transaction_id,
        'message': 'Payment successful! Booking confirmed.',
        'payment': payment.to_dict()
    })


@payment_bp.route('/history', methods=['GET'])
@login_required
def payment_history():
    payments = Payment.query.filter_by(user_id=current_user.user_id)\
                            .order_by(Payment.date.desc()).all()
    return jsonify({'payments': [p.to_dict() for p in payments]})


@payment_bp.route('/refund/<int:booking_id>', methods=['POST'])
@login_required
def request_refund(booking_id):
    booking = Booking.query.filter_by(
        booking_id=booking_id, user_id=current_user.user_id).first_or_404()

    if booking.status != 'cancelled':
        return jsonify({'success': False, 'message': 'Booking must be cancelled first'}), 400

    payment = Payment.query.filter_by(
        booking_id=booking_id, status='success').first()
    if not payment:
        return jsonify({'success': False, 'message': 'No payment found'}), 404

    payment.refund_status = 'requested'
    payment.refund_amount = float(payment.amount) * 0.9  # 90% refund
    booking.payment_status = 'refunded'

    db.session.commit()
    return jsonify({
        'success': True,
        'refund_amount': float(payment.refund_amount),
        'message': 'Refund of ₹{:.2f} will be processed in 5-7 business days.'.format(
            float(payment.refund_amount))
    })
