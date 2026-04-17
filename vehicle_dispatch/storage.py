import json
import os

class Storage:
    def __init__(self, vehicles_file="vehicle_dispatch/data/vehicles.json", dispatches_file="vehicle_dispatch/data/dispatches.json"):
        self.vehicles_file = vehicles_file
        self.dispatches_file = dispatches_file

    def _read_json(self, file_path):
        if not os.path.exists(file_path):
            return []
        with open(file_path, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def _write_json(self, file_path, data):
        temp_file = file_path + ".tmp"
        with open(temp_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        os.replace(temp_file, file_path)

    def load_vehicles(self):
        return self._read_json(self.vehicles_file)

    def save_vehicles(self, vehicles):
        self._write_json(self.vehicles_file, vehicles)

    def load_dispatches(self):
        return self._read_json(self.dispatches_file)

    def save_dispatches(self, dispatches):
        self._write_json(self.dispatches_file, dispatches)
