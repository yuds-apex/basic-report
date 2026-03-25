from flask import Blueprint, jsonify
#Blueprint = modular route container
from pathlib import Path
from services.report_service import load_data

#A mini Flask app that holds routes
main = Blueprint("main", __name__)

base_dir = Path(__file__).resolve().parent.parent
file_path = base_dir / "input_file" / "cvss_input.csv"

@main.route("/api/report", methods=["GET"])
def get_report():
    data = load_data(file_path)
    return jsonify(data)