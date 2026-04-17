import uuid
from vehicle_dispatch.storage import Storage

class VehicleManager:
    def __init__(self, storage=None):
        self.storage = storage or Storage()

    def create_vehicle(self, brand, model, license_plate):
        vehicles = self.storage.load_vehicles()
        vehicle_id = str(uuid.uuid4())
        new_vehicle = {
            "id": vehicle_id,
            "brand": brand,
            "model": model,
            "license_plate": license_plate,
            "status": "available"
        }
        vehicles.append(new_vehicle)
        self.storage.save_vehicles(vehicles)
        return vehicle_id

    def list_vehicles(self):
        return self.storage.load_vehicles()

    def update_vehicle_status(self, vehicle_id, status):
        vehicles = self.storage.load_vehicles()
        for v in vehicles:
            if v["id"] == vehicle_id:
                v["status"] = status
                self.storage.save_vehicles(vehicles)
                return True
        return False
