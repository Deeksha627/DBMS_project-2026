"""AI Itinerary & Recommendation Routes"""
from flask import Blueprint, request, jsonify, render_template
from utils.ai_recommendation import generate_itinerary, get_recommendations, predict_price

ai_bp = Blueprint('ai', __name__)


@ai_bp.route('/itinerary', methods=['POST'])
def itinerary():
    data = request.get_json()
    destination = data.get('destination', '')
    days = int(data.get('days', 3))
    budget = data.get('budget', 'medium')
    interests = data.get('interests', [])

    result = generate_itinerary(destination, days, budget, interests)
    return jsonify(result)


@ai_bp.route('/recommendations', methods=['GET'])
def recommendations():
    service_type = request.args.get('type', 'hotel')
    city = request.args.get('city', 'Mumbai')
    budget = request.args.get('budget', 'medium')

    result = get_recommendations(service_type, city, budget)
    return jsonify(result)


@ai_bp.route('/predict-price', methods=['GET'])
def predict_price_route():
    service_type = request.args.get('type', 'flight')
    service_id = int(request.args.get('id', 1))

    result = predict_price(service_type, service_id)
    return jsonify(result)


@ai_bp.route('/page')
def itinerary_page():
    return render_template('itinerary.html')
