import unittest
import os
import json
import shutil
from vehicle_dispatch.vehicle_manager import VehicleManager
from vehicle_dispatch.storage import Storage

class TestVehicleManager(unittest.TestCase):
    def setUp(self):
        self.test_dir = "tests/test_data"
        os.makedirs(self.test_dir, exist_ok=True)
        self.vehicles_file = os.path.join(self.test_dir, "vehicles.json")
        self.dispatches_file = os.path.join(self.test_dir, "dispatches.json")
        with open(self.vehicles_file, 'w') as f:
            json.dump([], f)
        with open(self.dispatches_file, 'w') as f:
            json.dump([], f)
        
        self.storage = Storage(self.vehicles_file, self.dispatches_file)
        self.v_mgr = VehicleManager(self.storage)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_create_vehicle(self):
        v_id = self.v_mgr.create_vehicle("Toyota", "Corolla", "ABC-1234")
        self.assertIsNotNone(v_id)
        vehicles = self.v_mgr.list_vehicles()
        self.assertEqual(len(vehicles), 1)
        self.assertEqual(vehicles[0]["brand"], "Toyota")
        self.assertEqual(vehicles[0]["status"], "available")

    def test_update_vehicle_status(self):
        v_id = self.v_mgr.create_vehicle("Tesla", "Model 3", "EV-999")
        success = self.v_mgr.update_vehicle_status(v_id, "rented")
        self.assertTrue(success)
        vehicles = self.v_mgr.list_vehicles()
        self.assertEqual(vehicles[0]["status"], "rented")

if __name__ == "__main__":
    unittest.main()
