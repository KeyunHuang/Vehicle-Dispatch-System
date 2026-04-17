import argparse
import sys
from vehicle_dispatch.vehicle_manager import VehicleManager
from vehicle_dispatch.dispatch_manager import DispatchManager

def main():
    parser = argparse.ArgumentParser(description="Vehicle Dispatch System CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Vehicle commands
    vehicle_parser = subparsers.add_parser("vehicle", help="Manage vehicles")
    vehicle_subparsers = vehicle_parser.add_subparsers(dest="subcommand")

    # add vehicle
    add_vehicle_parser = vehicle_subparsers.add_parser("add", help="Add a new vehicle")
    add_vehicle_parser.add_argument("--brand", required=True)
    add_vehicle_parser.add_argument("--model", required=True)
    add_vehicle_parser.add_argument("--license", required=True)

    # list vehicles
    vehicle_subparsers.add_parser("list", help="List all vehicles")

    # Dispatch commands
    dispatch_parser = subparsers.add_parser("dispatch", help="Manage dispatches")
    dispatch_subparsers = dispatch_parser.add_subparsers(dest="subcommand")

    # start dispatch
    start_dispatch_parser = dispatch_subparsers.add_parser("start", help="Start a new dispatch")
    start_dispatch_parser.add_argument("--vehicle-id", required=True)

    # end dispatch
    end_dispatch_parser = dispatch_subparsers.add_parser("end", help="End an active dispatch")
    end_dispatch_parser.add_argument("--dispatch-id", required=True)

    # check availability
    check_avail_parser = dispatch_subparsers.add_parser("check", help="Check vehicle availability")
    check_avail_parser.add_argument("--vehicle-id", required=True)

    args = parser.parse_args()

    v_mgr = VehicleManager()
    d_mgr = DispatchManager()

    if args.command == "vehicle":
        if args.subcommand == "add":
            v_id = v_mgr.create_vehicle(args.brand, args.model, args.license)
            print(f"Vehicle added successfully! ID: {v_id}")
        elif args.subcommand == "list":
            vehicles = v_mgr.list_vehicles()
            if not vehicles:
                print("No vehicles found.")
            else:
                for v in vehicles:
                    print(f"ID: {v['id']} | {v['brand']} {v['model']} ({v['license_plate']}) | Status: {v['status']}")
    
    elif args.command == "dispatch":
        if args.subcommand == "start":
            result = d_mgr.start_dispatch(args.vehicle_id)
            if result["success"]:
                print(f"Dispatch started successfully! ID: {result['dispatch_id']}")
            else:
                print(f"Error: {result['error']}")
        elif args.subcommand == "end":
            result = d_mgr.end_dispatch(args.dispatch_id)
            if result["success"]:
                print("Dispatch ended successfully!")
            else:
                print(f"Error: {result['error']}")
        elif args.subcommand == "check":
            status = d_mgr.check_availability(args.vehicle_id)
            print(f"Vehicle status: {status}")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
