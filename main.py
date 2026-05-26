from flask import Flask
from helper import (read_json,assign_packages,simulate_delivery,save_report)
from bonus import top_performer, visualize_routes
from testcases import test_cases_files

app = Flask(__name__)


@app.route("/")
def home():
    # step 1 read the json file
    data = read_json()

    # step 2 find nearset aget using eulid distance and assing to package
    assignments = assign_packages(data["packages"],data["agents"],data["warehouses"])

    # step 3 shedule dilivery and calculate total distance
    results = simulate_delivery(assignments,data["agents"],data["warehouses"])

    # step 4 save the reports 
    save_report(results)    
    return results


@app.route( "/top_performer" )
def top_performer_route():

    # step 1 read the json file
    data = read_json()

    # step 2 find nearset aget using eulid distance and assing to package
    assignments = assign_packages(data["packages"],data["agents"],data["warehouses"])

    # step 3 shedule dilivery and calculate total distance
    results = simulate_delivery(assignments,data["agents"],data["warehouses"])

    top_performer(results)

    return {
        "message": "CSV Exported Successfully"
    }


@app.route("/test_case")
def process_files():

    test_cases_files()

    return {
        "message": "All Files Processed Successfully"
    }


@app.route("/visualize-routes")
def visualize_route_api():

    data = read_json()
    assignments = assign_packages(data["packages"],data["agents"],data["warehouses"])
    visualize_routes(assignments,data["agents"],data["warehouses"])

    return {
        "message": "Routes Visualized Successfully"
    }





if __name__ == "__main__":

    app.run(port=8000,debug=True)