import uuid
from datetime import datetime
from vehicle_dispatch.storage import Storage
from vehicle_dispatch.vehicle_manager import VehicleManager

class DispatchManager:
    def __init__(self, storage=None, vehicle_manager=None):
        self.storage = storage or Storage()
        self.vehicle_manager = vehicle_manager or VehicleManager(self.storage)

    def start_dispatch(self, vehicle_id):
        vehicles = self.vehicle_manager.list_vehicles()
        vehicle = next((v for v in vehicles if v["id"] == vehicle_id), None)
        
        if not vehicle:
            return {"success": False, "error": "Vehicle not found"}
        
        if vehicle["status"] != "available":
            return {"success": False, "error": f"Vehicle is {vehicle['status']}"}
        
        # Create dispatch record
        dispatch_id = str(uuid.uuid4())
        dispatches = self.storage.load_dispatches()
        new_dispatch = {
            "id": dispatch_id,
            "vehicle_id": vehicle_id,
            "start_time": datetime.now().isoformat(),
            "end_time": None,
            "status": "active"
        }
        dispatches.append(new_dispatch)
        self.storage.save_dispatches(dispatches)
        
        # Update vehicle status
        self.vehicle_manager.update_vehicle_status(vehicle_id, "rented")
        
        return {"success": True, "dispatch_id": dispatch_id}

    def end_dispatch(self, dispatch_id):
        dispatches = self.storage.load_dispatches()
        dispatch = next((d for d in dispatches if d["id"] == dispatch_id), None)
        
        if not dispatch:
            return {"success": False, "error": "Dispatch not found"}
        
        if dispatch["status"] != "active":
            return {"success": False, "error": "Dispatch is already ended"}
        
        # Update dispatch record
        dispatch["status"] = "ended"
        dispatch["end_time"] = datetime.now().isoformat()
        self.storage.save_dispatches(dispatches)
        
        # Update vehicle status
        self.vehicle_manager.update_vehicle_status(dispatch["vehicle_id"], "available")
        
        return {"success": True}

    def check_availability(self, vehicle_id):
        vehicles = self.vehicle_manager.list_vehicles()
        vehicle = next((v for v in vehicles if v["id"] == vehicle_id), None)
        if vehicle:
            return vehicle["status"]
        return "not_found"
