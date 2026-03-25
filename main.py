from pathlib import Path
from app import create_app  #import Flask app factory from app package + init method "create_app"

#business logic
from services.report_service import (
    load_data,
    generate_csv_report,
    generate_html_report,
    generate_pdf_report
)

#create Flask app
app = create_app()

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    input_file = base_dir / "input_file" / "cvss_input.csv"
    output_dir = base_dir / "output"

    output_dir.mkdir(exist_ok=True)

    data = load_data(input_file)

    generate_csv_report(data, output_dir / "report.csv")
    generate_html_report(data, output_dir / "report.html")
    generate_pdf_report(data, output_dir / "report.pdf")

    #start API server
    app.run(debug=True)