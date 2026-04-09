"""Map and distance utilities."""
import math


def haversine(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates in km."""
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * \
        math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return round(R * c, 2)


# Major city coordinates
CITY_COORDS = {
    'Mumbai': (19.0760, 72.8777),
    'Delhi': (28.6139, 77.2090),
    'Bangalore': (12.9716, 77.5946),
    'Chennai': (13.0827, 80.2707),
    'Kolkata': (22.5726, 88.3639),
    'Hyderabad': (17.3850, 78.4867),
    'Jaipur': (26.9124, 75.7873),
    'Goa': (15.2993, 74.1240),
    'Pune': (18.5204, 73.8567),
    'Ahmedabad': (23.0225, 72.5714),
}

NEARBY_PLACES = {
    'Mumbai': [
        {'name': 'Chhatrapati Shivaji Terminus', 'type': 'Railway Station', 'lat': 18.9400, 'lon': 72.8347},
        {'name': 'Mumbai Airport (BOM)', 'type': 'Airport', 'lat': 19.0897, 'lon': 72.8656},
        {'name': 'Gateway of India', 'type': 'Attraction', 'lat': 18.9220, 'lon': 72.8347},
        {'name': 'Phoenix Mall', 'type': 'Shopping', 'lat': 19.0768, 'lon': 72.8777},
    ],
    'Delhi': [
        {'name': 'New Delhi Railway Station', 'type': 'Railway Station', 'lat': 28.6420, 'lon': 77.2194},
        {'name': 'Indira Gandhi Airport (DEL)', 'type': 'Airport', 'lat': 28.5562, 'lon': 77.1000},
        {'name': 'India Gate', 'type': 'Attraction', 'lat': 28.6129, 'lon': 77.2295},
        {'name': 'Select Citywalk', 'type': 'Shopping', 'lat': 28.5282, 'lon': 77.2193},
    ],
}


def get_nearby(city, lat=None, lon=None, radius_km=10):
    """Get nearby places for a city."""
    places = NEARBY_PLACES.get(city, [])
    if lat and lon:
        for p in places:
            p['distance_km'] = haversine(lat, lon, p['lat'], p['lon'])
        places = [p for p in places if p.get('distance_km', 0) <= radius_km]
        places.sort(key=lambda x: x.get('distance_km', 0))
    return places


def get_route_info(from_city, to_city):
    """Get estimated travel info between two cities."""
    c1 = CITY_COORDS.get(from_city)
    c2 = CITY_COORDS.get(to_city)
    if not c1 or not c2:
        return None
    distance = haversine(c1[0], c1[1], c2[0], c2[1])
    return {
        'from': from_city, 'to': to_city,
        'distance_km': distance,
        'est_drive_hours': round(distance / 60, 1),
        'est_train_hours': round(distance / 80, 1),
        'est_flight_hours': round(distance / 700 + 0.5, 1),
    }
