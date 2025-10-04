from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///carbon_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    company_name = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class CarbonFootprint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    electricity_usage = db.Column(db.Float, default=0)
    fuel_usage = db.Column(db.Float, default=0)
    transport_emissions = db.Column(db.Float, default=0)
    waste_emissions = db.Column(db.Float, default=0)
    supply_chain_emissions = db.Column(db.Float, default=0)
    total_emissions = db.Column(db.Float, nullable=False)
    date_recorded = db.Column(db.Date, default=datetime.utcnow().date)

# Routes
@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/<path:path>')
def serve_frontend(path):
    return send_from_directory('frontend', path)

# API Routes
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    if user and user.password == data['password']:  # In production, use proper password hashing
        return jsonify({'success': True, 'user_id': user.id, 'message': 'Login successful'})
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'success': False, 'message': 'Email already exists'}), 400

    user = User(
        username=data['username'],
        email=data['email'],
        password=data['password'],  # In production, hash the password
        company_name=data.get('company_name', '')
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({'success': True, 'user_id': user.id, 'message': 'Registration successful'})

@app.route('/api/dashboard/<int:user_id>')
def get_dashboard_data(user_id):
    # Get latest carbon footprint data
    latest_footprint = CarbonFootprint.query.filter_by(user_id=user_id).order_by(CarbonFootprint.date_recorded.desc()).first()

    if not latest_footprint:
        # Return default data if no records exist
        return jsonify({
            'emission_sources': {
                'labels': ['Electricity', 'Fuel', 'Transport', 'Waste', 'Supply Chain'],
                'data': [45, 25, 15, 10, 5]
            },
            'trends': {
                'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
                'datasets': [
                    {
                        'label': '2024 Emissions (t)',
                        'data': [22.5, 21.8, 20.3, 19.6, 18.9, 19.2, 20.1, 19.8, 19.5, 18.7, 18.3, 18.2]
                    },
                    {
                        'label': '2023 Emissions (t)',
                        'data': [25.8, 24.9, 23.7, 22.8, 22.1, 21.9, 22.5, 23.1, 22.8, 22.4, 21.9, 21.5]
                    }
                ]
            }
        })

    return jsonify({
        'emission_sources': {
            'labels': ['Electricity', 'Fuel', 'Transport', 'Waste', 'Supply Chain'],
            'data': [
                latest_footprint.electricity_usage,
                latest_footprint.fuel_usage,
                latest_footprint.transport_emissions,
                latest_footprint.waste_emissions,
                latest_footprint.supply_chain_emissions
            ]
        },
        'trends': {
            'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
            'datasets': [
                {
                    'label': '2024 Emissions (t)',
                    'data': [22.5, 21.8, 20.3, 19.6, 18.9, 19.2, 20.1, 19.8, 19.5, 18.7, 18.3, 18.2]
                },
                {
                    'label': '2023 Emissions (t)',
                    'data': [25.8, 24.9, 23.7, 22.8, 22.1, 21.9, 22.5, 23.1, 22.8, 22.4, 21.9, 21.5]
                }
            ]
        }
    })

@app.route('/api/calculate', methods=['POST'])
def calculate_footprint():
    data = request.get_json()
    user_id = data.get('user_id')

    # Simple calculation logic (in production, use proper emission factors)
    electricity_emissions = data.get('electricity', 0) * 0.5
    fuel_emissions = data.get('fuel', 0) * 2.3
    transport_emissions = data.get('transport', 0) * 0.2
    waste_emissions = data.get('waste', 0) * 0.1
    supply_chain_emissions = data.get('supply_chain', 0) * 0.3

    total_emissions = electricity_emissions + fuel_emissions + transport_emissions + waste_emissions + supply_chain_emissions

    # Save to database
    footprint = CarbonFootprint(
        user_id=user_id,
        electricity_usage=electricity_emissions,
        fuel_usage=fuel_emissions,
        transport_emissions=transport_emissions,
        waste_emissions=waste_emissions,
        supply_chain_emissions=supply_chain_emissions,
        total_emissions=total_emissions
    )
    db.session.add(footprint)
    db.session.commit()

    return jsonify({
        'success': True,
        'total_emissions': total_emissions,
        'breakdown': {
            'electricity': electricity_emissions,
            'fuel': fuel_emissions,
            'transport': transport_emissions,
            'waste': waste_emissions,
            'supply_chain': supply_chain_emissions
        }
    })

@app.route('/api/reports/<int:user_id>')
def get_reports_data(user_id):
    footprints = CarbonFootprint.query.filter_by(user_id=user_id).order_by(CarbonFootprint.date_recorded).all()

    if not footprints:
        return jsonify({
            'monthly_trends': {
                'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
                'datasets': [{
                    'label': '2024 Emissions (t)',
                    'data': [22.5, 21.8, 20.3, 19.6, 18.9, 19.2, 20.1, 19.8, 19.5, 18.7, 18.3, 18.2]
                }]
            },
            'emission_sources': {
                'labels': ['Energy', 'Fuel', 'Transport', 'Waste', 'Supply Chain'],
                'data': [45.7, 24.9, 15.0, 7.5, 6.9]
            },
            'benchmark': {
                'labels': ['Your Company', 'Industry Average', 'Best in Class', 'Regulatory Target'],
                'data': [0.45, 0.62, 0.32, 0.55]
            }
        })

    # Calculate averages for the user
    total_footprints = len(footprints)
    avg_electricity = sum(f.electricity_usage for f in footprints) / total_footprints
    avg_fuel = sum(f.fuel_usage for f in footprints) / total_footprints
    avg_transport = sum(f.transport_emissions for f in footprints) / total_footprints
    avg_waste = sum(f.waste_emissions for f in footprints) / total_footprints
    avg_supply_chain = sum(f.supply_chain_emissions for f in footprints) / total_footprints

    return jsonify({
        'monthly_trends': {
            'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
            'datasets': [{
                'label': '2024 Emissions (t)',
                'data': [f.total_emissions for f in footprints[-12:]]  # Last 12 records
            }]
        },
        'emission_sources': {
            'labels': ['Energy', 'Fuel', 'Transport', 'Waste', 'Supply Chain'],
            'data': [avg_electricity, avg_fuel, avg_transport, avg_waste, avg_supply_chain]
        },
        'benchmark': {
            'labels': ['Your Company', 'Industry Average', 'Best in Class', 'Regulatory Target'],
            'data': [sum(f.total_emissions for f in footprints)/total_footprints if footprints else 0, 0.62, 0.32, 0.55]
        }
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
