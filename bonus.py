import csv

def top_performer(results):
    best_agent = None
    best_efficiency = 0

    # Find Best Agent
    for agent_id, data in results.items():

        if data["efficiency"] < best_efficiency:

            best_efficiency = data["efficiency"]
            best_agent = agent_id

    print(f"\n Best Agent: {best_agent}")

    # Create CSV
    with open("top_performer.csv", "w", newline="") as file:
        writer = csv.writer(file)
        # Header
        writer.writerow(["agent_id","packages_delivered","total_distance","efficiency"])

        # Data
        writer.writerow([best_agent,results[best_agent]["packages_delivered"],results[best_agent]["total_distance"],
            results[best_agent]["efficiency"]])

    print(" CSV Exported Successfully")


def visualize_routes(assignments, agents, warehouses):

    print("\n" + "===============" )
    print(" ASCII ROUTE VISUALIZATION")
    print("===============" )

    for agent_id, packages in assignments.items():

        print(f"\AGENT: {agent_id}")

        current_position = agents[agent_id]

        print(f"START POSITION: {current_position}")

        for package in packages:

            warehouse_name = package["warehouse"]

            warehouse_position = warehouses[
                warehouse_name
            ]

            destination = package["destination"]

            print("\n====================")

            print(
                f"{agent_id} {current_position}"
            )

            print("↓")

            print(
                f" {warehouse_name} "
                f"{warehouse_position}"
            )

            print("↓")

            print(
                f"{package['id']}"
            )

            print("↓")

            print(
                f" DESTINATION "
                f"{destination}"
            )

            print(
                "\nROUTE: "
                f"{agent_id} ---> "
                f"{warehouse_name} ---> "
                f"{package['id']}"
            )

            current_position = destination