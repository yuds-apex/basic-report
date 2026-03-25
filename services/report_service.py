import csv
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table

def classify_severity(score):
    if score >= 9:
        return "Critical"
    elif score >= 7:
        return "High"
    elif score >= 4:
        return "Medium"
    return "Low"

def load_data(file_path):
    data = []
    with open(file_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            score = float(row["cvss_score"])
            row["severity"] = classify_severity(score)
            data.append(row)
    return data

def generate_csv_report(data, output_file):
    fieldnames = ["id", "asset", "hostname", "cvss_score", "severity", "description"]
    with open(output_file, "w", newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

def generate_html_report(data, output_file):
    html = "<html><body><h2>Vulnerability Report</h2><table border='1'>"
    html += "<tr><th>ID</th><th>Asset</th><th>Score</th><th>Severity</th><th>Description</th></tr>"

    for row in data:
        html += f"""
        <tr>
            <td>{row['id']}</td>
            <td>{row['asset']}</td>
            <td>{row['cvss_score']}</td>
            <td>{row['severity']}</td>
            <td>{row['description']}</td>
        </tr>
        """

    html += "</table></body></html>"

    with open(output_file, "w") as f:
        f.write(html)

def generate_pdf_report(data, output_file):
    #ReportLab expects string, not Path object, convert to string path
    doc = SimpleDocTemplate(str(output_file), pagesize=letter)

    table_data = [["ID", "Asset", "Score", "Severity", "Description"]]
    for row in data:
        table_data.append([
            row["id"],
            row["asset"],
            row["cvss_score"],
            row["severity"],
            row["description"]
        ])

    table = Table(table_data)
    doc.build([table])