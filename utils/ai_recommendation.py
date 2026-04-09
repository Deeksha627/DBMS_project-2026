"""
AI Itinerary Planner & Recommendation Engine
Rule-based + simple scoring system
"""
import random
from datetime import datetime, timedelta

ATTRACTIONS = {
    'Mumbai': [
        {'name': 'Gateway of India', 'type': 'monument', 'rating': 4.7, 'duration': '1-2 hrs', 'distance': '0 km'},
        {'name': 'Marine Drive', 'type': 'beach/promenade', 'rating': 4.6, 'duration': '1 hr', 'distance': '3 km'},
        {'name': 'Elephanta Caves', 'type': 'heritage', 'rating': 4.5, 'duration': '3-4 hrs', 'distance': '10 km'},
        {'name': 'Juhu Beach', 'type': 'beach', 'rating': 4.2, 'duration': '2 hrs', 'distance': '25 km'},
        {'name': 'Siddhivinayak Temple', 'type': 'temple', 'rating': 4.8, 'duration': '1 hr', 'distance': '7 km'},
        {'name': 'Haji Ali Dargah', 'type': 'religious', 'rating': 4.6, 'duration': '1 hr', 'distance': '6 km'},
        {'name': 'Dharavi', 'type': 'cultural', 'rating': 4.0, 'duration': '2 hrs', 'distance': '12 km'},
        {'name': 'Bandra-Worli Sea Link', 'type': 'architecture', 'rating': 4.4, 'duration': '30 mins', 'distance': '8 km'},
    ],
    'Delhi': [
        {'name': 'Red Fort', 'type': 'heritage', 'rating': 4.5, 'duration': '2-3 hrs', 'distance': '0 km'},
        {'name': 'Qutub Minar', 'type': 'monument', 'rating': 4.7, 'duration': '1-2 hrs', 'distance': '15 km'},
        {'name': 'India Gate', 'type': 'monument', 'rating': 4.6, 'duration': '1 hr', 'distance': '5 km'},
        {'name': 'Lotus Temple', 'type': 'religious', 'rating': 4.8, 'duration': '1 hr', 'distance': '18 km'},
        {'name': 'Humayun Tomb', 'type': 'heritage', 'rating': 4.6, 'duration': '2 hrs', 'distance': '8 km'},
        {'name': 'Chandni Chowk', 'type': 'market', 'rating': 4.3, 'duration': '2-3 hrs', 'distance': '2 km'},
        {'name': 'Akshardham Temple', 'type': 'religious', 'rating': 4.9, 'duration': '3-4 hrs', 'distance': '12 km'},
    ],
    'Jaipur': [
        {'name': 'Hawa Mahal', 'type': 'monument', 'rating': 4.7, 'duration': '1 hr', 'distance': '0 km'},
        {'name': 'Amber Fort', 'type': 'heritage', 'rating': 4.8, 'duration': '3 hrs', 'distance': '11 km'},
        {'name': 'City Palace', 'type': 'heritage', 'rating': 4.6, 'duration': '2 hrs', 'distance': '1 km'},
        {'name': 'Jantar Mantar', 'type': 'science/history', 'rating': 4.5, 'duration': '1 hr', 'distance': '1 km'},
        {'name': 'Nahargarh Fort', 'type': 'heritage', 'rating': 4.5, 'duration': '2 hrs', 'distance': '7 km'},
        {'name': 'Johari Bazaar', 'type': 'market', 'rating': 4.2, 'duration': '2 hrs', 'distance': '1 km'},
    ],
    'Goa': [
        {'name': 'Calangute Beach', 'type': 'beach', 'rating': 4.5, 'duration': 'Half day', 'distance': '0 km'},
        {'name': 'Baga Beach', 'type': 'beach', 'rating': 4.4, 'duration': 'Half day', 'distance': '2 km'},
        {'name': 'Basilica of Bom Jesus', 'type': 'religious', 'rating': 4.7, 'duration': '1 hr', 'distance': '10 km'},
        {'name': 'Fort Aguada', 'type': 'heritage', 'rating': 4.5, 'duration': '1-2 hrs', 'distance': '10 km'},
        {'name': 'Dudhsagar Falls', 'type': 'nature', 'rating': 4.8, 'duration': 'Full day', 'distance': '60 km'},
        {'name': 'Saturday Night Market', 'type': 'market', 'rating': 4.3, 'duration': '3 hrs', 'distance': '8 km'},
    ],
}

FOOD_RECOMMENDATIONS = {
    'Mumbai': ['Vada Pav at Anand', 'Pav Bhaji at Juhu Chowpatty', 'Seafood at Trishna', 'Cutting Chai'],
    'Delhi': ['Chole Bhature at Sita Ram', 'Paratha at Paranthe Wali Gali', 'Biryani at Karim\'s', 'Lassi at Old Delhi'],
    'Jaipur': ['Dal Baati Churma', 'Laal Maas', 'Ghewar at LMB', 'Pyaaz Kachori'],
    'Goa': ['Fish Curry Rice', 'Prawn Balchao', 'Bebinca', 'Feni'],
}

BUDGET_HOTELS = {
    'budget': {'price_range': '₹500-₹2000', 'examples': ['OYO Rooms', 'Zostel', 'FabHotel']},
    'medium': {'price_range': '₹2000-₹7000', 'examples': ['Lemon Tree', 'Radisson Blu', 'Novotel']},
    'luxury': {'price_range': '₹7000+', 'examples': ['Taj Hotels', 'Oberoi', 'ITC Hotels']},
}


def generate_itinerary(destination, days, budget, interests):
    """Generate an AI-based trip itinerary."""
    attractions = ATTRACTIONS.get(destination, ATTRACTIONS.get('Mumbai'))
    foods = FOOD_RECOMMENDATIONS.get(destination, FOOD_RECOMMENDATIONS.get('Mumbai'))
    hotel_info = BUDGET_HOTELS.get(budget, BUDGET_HOTELS['medium'])

    itinerary = {
        'destination': destination,
        'days': days,
        'budget': budget,
        'estimated_cost': _estimate_cost(days, budget),
        'best_time_to_visit': _best_time(destination),
        'hotel_recommendation': hotel_info,
        'day_plans': [],
        'food_recommendations': foods,
        'tips': _travel_tips(destination),
    }

    used_attractions = []
    shuffled = attractions.copy()
    random.shuffle(shuffled)

    for day in range(1, days + 1):
        daily_attractions = []
        for attr in shuffled:
            if attr not in used_attractions and len(daily_attractions) < 3:
                daily_attractions.append(attr)
                used_attractions.append(attr)

        itinerary['day_plans'].append({
            'day': day,
            'title': f'Day {day} - Explore {destination}',
            'morning': {
                'time': '8:00 AM',
                'activity': daily_attractions[0] if daily_attractions else {'name': 'Free exploration'},
                'meal': 'Breakfast at hotel',
            },
            'afternoon': {
                'time': '12:00 PM',
                'activity': daily_attractions[1] if len(daily_attractions) > 1 else {'name': 'Local market visit'},
                'meal': f'Lunch: {random.choice(foods)}',
            },
            'evening': {
                'time': '5:00 PM',
                'activity': daily_attractions[2] if len(daily_attractions) > 2 else {'name': 'Sunset viewpoint'},
                'meal': f'Dinner: {random.choice(foods)}',
            },
        })

    return {'success': True, 'itinerary': itinerary}


def get_recommendations(service_type, city, budget):
    """Simple content-based recommendation."""
    tips = {
        'flight': f'Book flights to {city} 3-4 weeks in advance for best prices.',
        'hotel': f'Best areas to stay in {city}: city center for convenience.',
        'car': f'Self-drive cars are available from ₹1200/day in {city}.',
    }
    return {
        'success': True,
        'service_type': service_type,
        'city': city,
        'recommendations': tips.get(service_type, 'Explore the best options'),
        'nearby_attractions': ATTRACTIONS.get(city, [])[:4],
        'food': FOOD_RECOMMENDATIONS.get(city, []),
    }


def predict_price(service_type, service_id):
    """Simple dynamic pricing prediction."""
    import random
    base_change = random.uniform(-0.15, 0.25)
    tomorrow_change = random.uniform(-0.10, 0.30)

    return {
        'success': True,
        'service_type': service_type,
        'service_id': service_id,
        'today_factor': 1.0,
        'tomorrow_factor': round(1 + base_change, 2),
        'day_after_factor': round(1 + tomorrow_change, 2),
        'recommendation': 'Book today' if base_change > 0 else 'Wait for tomorrow',
        'demand': 'High' if base_change > 0.1 else 'Medium' if base_change > 0 else 'Low',
    }


def _estimate_cost(days, budget):
    costs = {'budget': 1500, 'medium': 4000, 'luxury': 12000}
    per_day = costs.get(budget, 4000)
    return {'per_day': per_day, 'total': per_day * days,
            'breakdown': {'hotel': int(per_day * 0.4), 'food': int(per_day * 0.25),
                          'transport': int(per_day * 0.2), 'activities': int(per_day * 0.15)}}


def _best_time(destination):
    times = {
        'Mumbai': 'November to February (winter)',
        'Delhi': 'October to March',
        'Goa': 'November to February',
        'Jaipur': 'October to March',
    }
    return times.get(destination, 'October to March (generally best across India)')


def _travel_tips(destination):
    tips = {
        'Mumbai': ['Use local trains for cheap travel', 'Best street food at Juhu beach', 'Book taxis via app'],
        'Delhi': ['Avoid summer (May-June)', 'Use Delhi Metro', 'Carry water always'],
        'Goa': ['Rent a scooter', 'Try local shacks over restaurants', 'Night markets are great'],
        'Jaipur': ['Hire an auto for the day', 'Bargain at markets', 'Visit forts at sunrise'],
    }
    return tips.get(destination, ['Carry local cash', 'Book accommodation in advance', 'Try local food'])
