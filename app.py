from flask import Flask, render_template, request, jsonify
import json
import os
from sklearn.linear_model import LinearRegression  # For optional ML

app = Flask(__name__)

# Load appliance data
with open('data/appliances.json') as f:
    appliances = json.load(f)

# Constants
EMISSION_FACTOR = 0.82  # kg CO2/kWh for grid
SOLAR_EMISSION_FACTOR = 0.05  # kg CO2/kWh for solar
UNIT_COST = 50  # PKR per kWh
PEAK_SUNLIGHT_HOURS = 5  # hours/day
TREE_ABSORPTION = 22  # kg CO2/year per tree

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/grid')
def grid_form():
    return render_template('grid_form.html', appliances=appliances)

@app.route('/solar')
def solar_form():
    return render_template('solar_form.html')

@app.route('/calculate_grid', methods=['POST'])
def calculate_grid():
    data = request.json
    total_energy_daily = 0
    appliance_data = []
    
    for appliance in data['appliances']:
        watts = appliance['power']
        hours = appliance['hours']
        qty = appliance['quantity']
        energy = (watts * hours * qty) / 1000  # kWh/day
        total_energy_daily += energy
        appliance_data.append({
            'name': appliance['name'],
            'energy': energy
        })
    
    monthly_energy = total_energy_daily * 30
    monthly_bill = monthly_energy * UNIT_COST
    co2_emission = monthly_energy * EMISSION_FACTOR
    trees_needed = co2_emission / TREE_ABSORPTION * 12  # Annual to monthly
    
    # Solar recommendation
    solar_capacity = total_energy_daily / PEAK_SUNLIGHT_HOURS
    solar_co2 = monthly_energy * SOLAR_EMISSION_FACTOR
    co2_reduction = co2_emission - solar_co2
    monthly_savings = monthly_bill  # Assuming full switch
    
    # Optional ML prediction (simple linear regression for future usage)
    # Assuming historical data; here, just a placeholder
    future_energy = monthly_energy * 1.05  # 5% increase prediction
    
    return jsonify({
        'monthly_energy': monthly_energy,
        'monthly_bill': monthly_bill,
        'co2_emission': co2_emission,
        'trees_needed': trees_needed,
        'solar_capacity': solar_capacity,
        'co2_reduction': co2_reduction,
        'monthly_savings': monthly_savings,
        'appliance_data': appliance_data,
        'future_energy': future_energy
    })

@app.route('/calculate_solar', methods=['POST'])
def calculate_solar():
    data = request.json
    capacity = data['capacity']
    daily_usage = data['daily_usage']
    
    monthly_generation = capacity * PEAK_SUNLIGHT_HOURS * 30
    co2_saved = monthly_generation * (EMISSION_FACTOR - SOLAR_EMISSION_FACTOR)
    efficiency = (daily_usage / PEAK_SUNLIGHT_HOURS) * 100  # %
    
    return jsonify({
        'monthly_generation': monthly_generation,
        'co2_saved': co2_saved,
        'efficiency': efficiency,
        'suggestions': ['Add battery storage for 2-3 days backup', 'Clean panels monthly for 5% efficiency boost']
    })

if __name__ == '__main__':
    app.run(debug=True)