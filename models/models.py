from app import db


class Admin(db.Model):
    __tablename__ = 'admins'
    admin_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def get_id(self): return str(self.admin_id)
    def to_dict(self):
        return {'admin_id': self.admin_id, 'name': self.name, 'email': self.email}


class Flight(db.Model):
    __tablename__ = 'flights'
    flight_id = db.Column(db.Integer, primary_key=True)
    flight_name = db.Column(db.String(100), nullable=False)
    airline = db.Column(db.String(100))
    from_city = db.Column(db.String(100), nullable=False)
    to_city = db.Column(db.String(100), nullable=False)
    departure_time = db.Column(db.DateTime, nullable=False)
    arrival_time = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.String(20))
    seats_available = db.Column(db.Integer, default=0)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    seat_classes = db.Column(db.JSON)
    rating = db.Column(db.Numeric(3, 1), default=4.0)
    image = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'flight_id': self.flight_id, 'flight_name': self.flight_name,
            'airline': self.airline, 'from_city': self.from_city,
            'to_city': self.to_city,
            'departure_time': str(self.departure_time),
            'arrival_time': str(self.arrival_time),
            'duration': self.duration, 'seats_available': self.seats_available,
            'price': float(self.price), 'seat_classes': self.seat_classes,
            'rating': float(self.rating) if self.rating else 4.0
        }


class Train(db.Model):
    __tablename__ = 'trains'
    train_id = db.Column(db.Integer, primary_key=True)
    train_name = db.Column(db.String(100), nullable=False)
    train_number = db.Column(db.String(20))
    from_station = db.Column(db.String(100), nullable=False)
    to_station = db.Column(db.String(100), nullable=False)
    departure_time = db.Column(db.DateTime, nullable=False)
    arrival_time = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.String(20))
    seats_available = db.Column(db.Integer, default=0)
    class_types = db.Column(db.JSON)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    tatkal_quota = db.Column(db.Integer, default=50)
    rating = db.Column(db.Numeric(3, 1), default=4.0)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'train_id': self.train_id, 'train_name': self.train_name,
            'train_number': self.train_number,
            'from_station': self.from_station, 'to_station': self.to_station,
            'departure_time': str(self.departure_time),
            'arrival_time': str(self.arrival_time),
            'duration': self.duration, 'seats_available': self.seats_available,
            'class_types': self.class_types,
            'price': float(self.price), 'tatkal_quota': self.tatkal_quota,
            'rating': float(self.rating) if self.rating else 4.0
        }


class Bus(db.Model):
    __tablename__ = 'buses'
    bus_id = db.Column(db.Integer, primary_key=True)
    bus_name = db.Column(db.String(100), nullable=False)
    operator = db.Column(db.String(100))
    from_city = db.Column(db.String(100), nullable=False)
    to_city = db.Column(db.String(100), nullable=False)
    departure_time = db.Column(db.DateTime, nullable=False)
    arrival_time = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.String(20))
    seat_type = db.Column(db.Enum('AC', 'Non-AC', 'Sleeper', 'AC Sleeper'), default='AC')
    seats_available = db.Column(db.Integer, default=0)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    rating = db.Column(db.Numeric(3, 1), default=4.0)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'bus_id': self.bus_id, 'bus_name': self.bus_name,
            'operator': self.operator, 'from_city': self.from_city,
            'to_city': self.to_city,
            'departure_time': str(self.departure_time),
            'arrival_time': str(self.arrival_time),
            'duration': self.duration, 'seat_type': self.seat_type,
            'seats_available': self.seats_available,
            'price': float(self.price),
            'rating': float(self.rating) if self.rating else 4.0
        }


class Hotel(db.Model):
    __tablename__ = 'hotels'
    hotel_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    city = db.Column(db.String(100))
    room_types = db.Column(db.JSON)
    price_per_night = db.Column(db.Numeric(10, 2), nullable=False)
    facilities = db.Column(db.JSON)
    images = db.Column(db.JSON)
    reviews = db.Column(db.JSON, default=list)
    nearby_places = db.Column(db.JSON)
    distance_from_airport = db.Column(db.Numeric(5, 2))
    distance_from_station = db.Column(db.Numeric(5, 2))
    rating = db.Column(db.Numeric(3, 1), default=4.0)
    stars = db.Column(db.Integer, default=3)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'hotel_id': self.hotel_id, 'name': self.name,
            'location': self.location, 'city': self.city,
            'room_types': self.room_types,
            'price_per_night': float(self.price_per_night),
            'facilities': self.facilities, 'images': self.images,
            'reviews': self.reviews or [],
            'nearby_places': self.nearby_places,
            'distance_from_airport': float(self.distance_from_airport) if self.distance_from_airport else None,
            'distance_from_station': float(self.distance_from_station) if self.distance_from_station else None,
            'rating': float(self.rating) if self.rating else 4.0,
            'stars': self.stars
        }


class Car(db.Model):
    __tablename__ = 'cars'
    car_id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100), nullable=False)
    seats = db.Column(db.Integer, default=4)
    type = db.Column(db.Enum('Hatchback', 'Sedan', 'SUV', 'Luxury', 'Van'), default='Sedan')
    fuel_type = db.Column(db.Enum('Petrol', 'Diesel', 'Electric', 'Hybrid'), default='Petrol')
    price_per_day = db.Column(db.Numeric(10, 2), nullable=False)
    availability = db.Column(db.Boolean, default=True)
    image = db.Column(db.String(255))
    city = db.Column(db.String(100))
    rating = db.Column(db.Numeric(3, 1), default=4.0)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'car_id': self.car_id, 'company': self.company, 'model': self.model,
            'seats': self.seats, 'type': self.type, 'fuel_type': self.fuel_type,
            'price_per_day': float(self.price_per_day),
            'availability': self.availability, 'city': self.city,
            'rating': float(self.rating) if self.rating else 4.0
        }


class Booking(db.Model):
    __tablename__ = 'bookings'
    booking_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    service_type = db.Column(db.Enum('flight', 'train', 'bus', 'hotel', 'car'), nullable=False)
    service_id = db.Column(db.Integer, nullable=False)
    from_date = db.Column(db.Date, nullable=False)
    to_date = db.Column(db.Date)
    seat_number = db.Column(db.String(20))
    room_number = db.Column(db.String(20))
    passengers = db.Column(db.Integer, default=1)
    selected_class = db.Column(db.String(50))
    total_price = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.Enum('confirmed', 'cancelled', 'pending', 'completed'), default='pending')
    payment_status = db.Column(db.Enum('paid', 'pending', 'refunded', 'failed'), default='pending')
    special_requests = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    payments = db.relationship('Payment', backref='booking', lazy=True)

    def to_dict(self):
        return {
            'booking_id': self.booking_id, 'user_id': self.user_id,
            'service_type': self.service_type, 'service_id': self.service_id,
            'from_date': str(self.from_date), 'to_date': str(self.to_date) if self.to_date else None,
            'seat_number': self.seat_number, 'room_number': self.room_number,
            'passengers': self.passengers, 'selected_class': self.selected_class,
            'total_price': float(self.total_price),
            'status': self.status, 'payment_status': self.payment_status,
            'special_requests': self.special_requests,
            'created_at': str(self.created_at)
        }


class Payment(db.Model):
    __tablename__ = 'payments'
    payment_id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('bookings.booking_id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.Enum('UPI', 'Credit Card', 'Debit Card', 'Net Banking', 'Wallet'), default='UPI')
    transaction_id = db.Column(db.String(100))
    status = db.Column(db.Enum('success', 'failed', 'pending', 'refunded'), default='pending')
    refund_status = db.Column(db.Enum('none', 'requested', 'processed'), default='none')
    refund_amount = db.Column(db.Numeric(10, 2), default=0)
    date = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            'payment_id': self.payment_id, 'booking_id': self.booking_id,
            'user_id': self.user_id, 'amount': float(self.amount),
            'payment_method': self.payment_method,
            'transaction_id': self.transaction_id,
            'status': self.status, 'refund_status': self.refund_status,
            'refund_amount': float(self.refund_amount) if self.refund_amount else 0,
            'date': str(self.date)
        }
