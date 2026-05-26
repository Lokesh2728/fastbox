import json
import random
from datetime import datetime, timedelta

def read_json():

    with open("data.json", "r") as file:
        data = json.load(file)
    return data


def save_report(report):

    with open("report.json", "w") as file:

        json.dump(report, file, indent=4)

    print("\n Report Saved Successfully")



def euclidean_distance(point_a, point_b):
    x = point_b[0] - point_a[0]
    y = point_b[1] - point_a[1]
    return ((x * x) + (y * y)) ** 0.5


def assign_packages(packages, agents, warehouses):

    assignments = {}

    for package in packages:

        print("\n" + "================" )
        print(f"PACKAGE: {package['id']}")

        warehouse_name = package["warehouse"]
        warehouse_position = warehouses[warehouse_name]
        print(f" Warehouse: {warehouse_name}")
        print(f" Warehouse Position: {warehouse_position}")
        nearest_agent = None
        minimum_distance = float("inf")
        for agent_id, agent_position in agents.items():
            print("\n")
            print(f" Agent: {agent_id}")
            print(f" Agent Position: {agent_position}")
            
            distance = euclidean_distance(agent_position,warehouse_position)

            print(f" Distance from {agent_id} " f"to {warehouse_name}: "f"{round(distance, 2)}")

            if distance < minimum_distance:
                minimum_distance = distance
                nearest_agent = agent_id

        print("\n FINAL ASSIGNMENT")
        print(f"Package {package['id']} "f"assigned to  {nearest_agent}")

        print(f"Minimum Distance: "f"{round(minimum_distance, 2)}")

        if nearest_agent not in assignments:
            assignments[nearest_agent] = []

        assignments[nearest_agent].append(package)

    return assignments





def simulate_delivery(assignments, agents, warehouses):

    results = {}

    for agent_id, packages in assignments.items():

        print("\n" + "==================" )
        print(f"AGENT: {agent_id}")
        current_position = agents[agent_id]

        total_distance = 0
        delivery_logs = []

        for package in packages:
            warehouse_position = warehouses[package["warehouse"]]
            destination = package["destination"]

            # Agent → Warehouse
            distance1 = euclidean_distance(current_position,warehouse_position)

            # Warehouse → Destination
            distance2 = euclidean_distance(warehouse_position,
                destination)

            trip_distance = distance1 + distance2
            total_distance += trip_distance

            # Random Delay
            delay_minutes = random.randint(5, 30)

            # Delivery Time Logic
            # Assume 1 distance = 2 minutes

            travel_minutes = int(trip_distance * 2)

            total_minutes = (travel_minutes +delay_minutes)

            arrival_time = (datetime.now() +timedelta(minutes=total_minutes))

            # Package Status
            status = random.choice(["DELIVERED","DELAYED"])
            log = {
                "package_id": package["id"],
                "warehouse": package["warehouse"],
                "destination": destination,
                "trip_distance": round(trip_distance,2),
                "delay_minutes": delay_minutes,
                "estimated_arrival": arrival_time.strftime(
                    "%H:%M:%S"),
                "status": status
            }

            delivery_logs.append(log)

            print("\n PACKAGE:", package["id"])

            print(f"Trip Distance: "
                f"{round(trip_distance, 2)}")

            print(
                f" Delay: "f"{delay_minutes} mins")

            print(f"ETA: "f"{arrival_time.strftime('%H:%M:%S')}")
            print(f"Status: {status}")

            # Agent moves
            current_position = destination

        package_count = len(packages)

        efficiency = total_distance / package_count

        results[agent_id] = {
            "packages_delivered": package_count,
            "total_distance": round(total_distance,2),
            "efficiency": round(efficiency,2),
            "delivery_logs": delivery_logs
        }

    return results

