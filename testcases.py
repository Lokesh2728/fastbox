import os
import json
from helper import *
def test_cases_files():

    input_folder = "testcases"
    output_folder = "reports"

    # Create reports folder if not exists
    os.makedirs(output_folder, exist_ok=True)

    # Read all files
    files = os.listdir(input_folder)

    for file_name in files:

        # only json files
        if file_name.endswith(".json"):

            print(f" Processing File: {file_name}")

            file_path = os.path.join(input_folder,file_name)

            # Read JSON
            with open(file_path, "r") as file:

                data = json.load(file)

            # assign packages
            assignments = assign_packages(data["packages"],data["agents"],data["warehouses"])

            # aimulate Delivery
            results = simulate_delivery(assignments,data["agents"],data["warehouses"])

            # create report name
            report_name = (file_name.replace(".json", "_report.json"))

            report_path = os.path.join(output_folder,report_name)

            # save the report of test cases
            with open(report_path, "w") as report_file:
                json.dump(results,report_file,indent=4)

            print(f"Report Saved: {report_name}")