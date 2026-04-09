from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from app import db
from models.models import Flight, Train, Bus, Hotel, Car, Booking
from utils.filters import apply_filters
from datetime import datetime

booking_bp = Blueprint('booking', __name__)


# ─── Search Endpoints ──────────────────────────────────────────────────────────

@booking_bp.route('/search/flights', methods=['GET'])
def search_flights():
    from_city = request.args.get('from')
    to_city = request.args.get('to')
    date = request.args.get('date')
    passengers = int(request.args.get('passengers', 1))

    query = Flight.query
    if from_city:
        query = query.filter(Flight.from_city.ilike(f'%{from_city}%'))
    if to_city:
        query = query.filter(Flight.to_city.ilike(f'%{to_city}%'))
    if date:
        query = query.filter(db.func.date(Flight.departure_time) == date)
    query = query.filter(Flight.seats_available >= passengers)

    flights = query.all()
    flights = apply_filters(flights, request.args)
    return jsonify({'flights': [f.to_dict() for f in flights], 'count': len(flights)})


@booking_bp.route('/search/trains', methods=['GET'])
def search_trains():
    from_station = request.args.get('from')
    to_station = request.args.get('to')
    date = request.args.get('date')

    query = Train.query
    if from_station:
        query = query.filter(Train.from_station.ilike(f'%{from_station}%'))
    if to_station:
        query = query.filter(Train.to_station.ilike(f'%{to_station}%'))
    if date:
        query = query.filter(db.func.date(Train.departure_time) == date)

    trains = query.all()
    trains = apply_filters(trains, request.args)
    return jsonify({'trains': [t.to_dict() for t in trains], 'count': len(trains)})


@booking_bp.route('/search/buses', methods=['GET'])
def search_buses():
    from_city = request.args.get('from')
    to_city = request.args.get('to')
    date = request.args.get('date')
    seat_type = request.args.get('seat_type')

    query = Bus.query
    if from_city:
        query = query.filter(Bus.from_city.ilike(f'%{from_city}%'))
    if to_city:
        query = query.filter(Bus.to_city.ilike(f'%{to_city}%'))
    if date:
        query = query.filter(db.func.date(Bus.departure_time) == date)
    if seat_type:
        query = query.filter(Bus.seat_type == seat_type)

    buses = query.all()
    buses = apply_filters(buses, request.args)
    return jsonify({'buses': [b.to_dict() for b in buses], 'count': len(buses)})


@booking_bp.route('/search/hotels', methods=['GET'])
def search_hotels():
    city = request.args.get('city')
    check_in = request.args.get('check_in')
    check_out = request.args.get('check_out')
    guests = int(request.args.get('guests', 1))

    query = Hotel.query
    if city:
        query = query.filter(Hotel.city.ilike(f'%{city}%'))

    hotels = query.all()
    hotels = apply_filters(hotels, request.args)
    return jsonify({'hotels': [h.to_dict() for h in hotels], 'count': len(hotels)})


@booking_bp.route('/search/cars', methods=['GET'])
def search_cars():
    city = request.args.get('city')
    car_type = request.args.get('type')
    pickup_date = request.args.get('pickup_date')

    query = Car.query.filter_by(availability=True)
    if city:
        query = query.filter(Car.city.ilike(f'%{city}%'))
    if car_type:
        query = query.filter(Car.type == car_type)

    cars = query.all()
    cars = apply_filters(cars, request.args)
    return jsonify({'cars': [c.to_dict() for c in cars], 'count': len(cars)})


# ─── Detail Endpoints ──────────────────────────────────────────────────────────

@booking_bp.route('/flight/<int:flight_id>', methods=['GET'])
def get_flight(flight_id):
    flight = Flight.query.get_or_404(flight_id)
    return jsonify(flight.to_dict())


@booking_bp.route('/train/<int:train_id>', methods=['GET'])
def get_train(train_id):
    train = Train.query.get_or_404(train_id)
    return jsonify(train.to_dict())


@booking_bp.route('/hotel/<int:hotel_id>', methods=['GET'])
def get_hotel(hotel_id):
    hotel = Hotel.query.get_or_404(hotel_id)
    return jsonify(hotel.to_dict())


@booking_bp.route('/car/<int:car_id>', methods=['GET'])
def get_car(car_id):
    car = Car.query.get_or_404(car_id)
    return jsonify(car.to_dict())


# ─── Booking Endpoints ─────────────────────────────────────────────────────────

@booking_bp.route('/create', methods=['POST'])
@login_required
def create_booking():
    data = request.get_json()
    service_type = data.get('service_type')
    service_id = data.get('service_id')
    from_date = data.get('from_date')
    to_date = data.get('to_date')
    passengers = data.get('passengers', 1)
    selected_class = data.get('selected_class')
    seat_number = data.get('seat_number')
    room_number = data.get('room_number')
    special_requests = data.get('special_requests')

    # Calculate price
    total_price = 0
    if service_type == 'flight':
        flight = Flight.query.get_or_404(service_id)
        classes = flight.seat_classes or {}
        total_price = float(classes.get(selected_class, flight.price)) * passengers
    elif service_type == 'train':
        train = Train.query.get_or_404(service_id)
        classes = train.class_types or {}
        total_price = float(classes.get(selected_class, train.price)) * passengers
    elif service_type == 'bus':
        bus = Bus.query.get_or_404(service_id)
        total_price = float(bus.price) * passengers
    elif service_type == 'hotel':
        hotel = Hotel.query.get_or_404(service_id)
        from datetime import date as dt
        nights = (datetime.strptime(to_date, '%Y-%m-%d').date() -
                  datetime.strptime(from_date, '%Y-%m-%d').date()).days
        room_types = hotel.room_types or {}
        total_price = float(room_types.get(room_number, hotel.price_per_night)) * max(nights, 1)
    elif service_type == 'car':
        car = Car.query.get_or_404(service_id)
        days = (datetime.strptime(to_date, '%Y-%m-%d').date() -
                datetime.strptime(from_date, '%Y-%m-%d').date()).days
        total_price = float(car.price_per_day) * max(days, 1)

    booking = Booking(
        user_id=current_user.user_id,
        service_type=service_type,
        service_id=service_id,
        from_date=datetime.strptime(from_date, '%Y-%m-%d').date(),
        to_date=datetime.strptime(to_date, '%Y-%m-%d').date() if to_date else None,
        seat_number=seat_number,
        room_number=room_number,
        passengers=passengers,
        selected_class=selected_class,
        total_price=total_price,
        status='pending',
        payment_status='pending',
        special_requests=special_requests
    )
    db.session.add(booking)
    db.session.commit()

    return jsonify({'success': True, 'booking': booking.to_dict(),
                    'booking_id': booking.booking_id, 'total_price': total_price})


@booking_bp.route('/history', methods=['GET'])
@login_required
def booking_history():
    bookings = Booking.query.filter_by(user_id=current_user.user_id)\
                            .order_by(Booking.created_at.desc()).all()
    return jsonify({'bookings': [b.to_dict() for b in bookings]})


@booking_bp.route('/cancel/<int:booking_id>', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.filter_by(
        booking_id=booking_id, user_id=current_user.user_id).first_or_404()
    if booking.status in ['confirmed', 'pending']:
        booking.status = 'cancelled'
        db.session.commit()
        return jsonify({'success': True, 'message': 'Booking cancelled. Refund will be processed in 5-7 days.'})
    return jsonify({'success': False, 'message': 'Cannot cancel this booking'}), 400


@booking_bp.route('/page')
def booking_page():
    return render_template('booking.html')
