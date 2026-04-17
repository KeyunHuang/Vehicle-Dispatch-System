import unittest
import os
import json
import shutil
from vehicle_dispatch.vehicle_manager import VehicleManager
from vehicle_dispatch.dispatch_manager import DispatchManager
from vehicle_dispatch.storage import Storage

class TestDispatchLifecycle(unittest.TestCase):
    def setUp(self):
        self.test_dir = "tests/test_data_dispatch"
        os.makedirs(self.test_dir, exist_ok=True)
        self.vehicles_file = os.path.join(self.test_dir, "vehicles.json")
        self.dispatches_file = os.path.join(self.test_dir, "dispatches.json")
        with open(self.vehicles_file, 'w') as f:
            json.dump([], f)
        with open(self.dispatches_file, 'w') as f:
            json.dump([], f)
        
        self.storage = Storage(self.vehicles_file, self.dispatches_file)
        self.v_mgr = VehicleManager(self.storage)
        self.d_mgr = DispatchManager(self.storage, self.v_mgr)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_full_lifecycle(self):
        # 1. Add vehicle
        v_id = self.v_mgr.create_vehicle("Ford", "Focus", "FO-123")
        
        # 2. Check initial availability
        self.assertEqual(self.d_mgr.check_availability(v_id), "available")
        
        # 3. Start dispatch
        res_start = self.d_mgr.start_dispatch(v_id)
        self.assertTrue(res_start["success"])
        dispatch_id = res_start["dispatch_id"]
        
        # 4. Check status (should be rented/unavailable)
        self.assertEqual(self.d_mgr.check_availability(v_id), "rented")
        
        # 5. Fail to dispatch again
        res_fail = self.d_mgr.start_dispatch(v_id)
        self.assertFalse(res_fail["success"])
        self.assertIn("rented", res_fail["error"])
        
        # 6. End dispatch
        res_end = self.d_mgr.end_dispatch(dispatch_id)
        self.assertTrue(res_end["success"])
        
        # 7. Check status (should be available)
        self.assertEqual(self.d_mgr.check_availability(v_id), "available")

if __name__ == "__main__":
    unittest.main()
