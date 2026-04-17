from flask import Flask, request, jsonify
from flask_cors import CORS
from vehicle_dispatch.vehicle_manager import VehicleManager
from vehicle_dispatch.dispatch_manager import DispatchManager

app = Flask(__name__)
CORS(app)

v_mgr = VehicleManager()
d_mgr = DispatchManager()

@app.route('/api/vehicles', methods=['GET'])
def get_vehicles():
    vehicles = v_mgr.list_vehicles()
    return jsonify(vehicles)

@app.route('/api/stats', methods=['GET'])
def get_stats():
    vehicles = v_mgr.list_vehicles()
    dispatches = d_mgr.storage.load_dispatches()
    
    total_vehicles = len(vehicles)
    available_vehicles = len([v for v in vehicles if v['status'] == 'available'])
    rented_vehicles = len([v for v in vehicles if v['status'] == 'rented'])
    total_dispatches = len(dispatches)
    
    return jsonify({
        "total_vehicles": total_vehicles,
        "available_vehicles": available_vehicles,
        "rented_vehicles": rented_vehicles,
        "total_dispatches": total_dispatches
    })

@app.route('/api/dispatches', methods=['GET'])
def get_dispatches():
    dispatches = d_mgr.storage.load_dispatches()
    return jsonify(dispatches)

@app.route('/api/vehicles', methods=['POST'])
def add_vehicle():
    data = request.json
    v_id = v_mgr.create_vehicle(data['brand'], data['model'], data['license'])
    return jsonify({"id": v_id, "status": "success"})

@app.route('/api/dispatch/start', methods=['POST'])
def start_dispatch():
    data = request.json
    result = d_mgr.start_dispatch(data['vehicle_id'])
    return jsonify(result)

@app.route('/api/dispatch/end', methods=['POST'])
def end_dispatch():
    data = request.json
    result = d_mgr.end_dispatch(data['dispatch_id'])
    return jsonify(result)

@app.route('/api/dispatch/check/<vehicle_id>', methods=['GET'])
def check_availability(vehicle_id):
    status = d_mgr.check_availability(vehicle_id)
    return jsonify({"status": status})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
