import json
import csv
import os
from jinja2 import Template

def export_to_json(project, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(project, f, indent=2)

def export_to_csv(project, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Metric', 'Value'])
        for key, value in project['metrics'].items():
            if key != 'warnings':
                writer.writerow([key, value])
        writer.writerow(['Warnings'])
        for warning in project['metrics']['warnings']:
            writer.writerow([warning])
        writer.writerow(['AI Insights'])
        for insight in project['ai_insights']:
            writer.writerow([f"{insight['file']}: {insight['query']} - {insight['response']}"])

def export_to_html(project, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open('reports/templates/report.html') as f:
        template = Template(f.read())
    html_content = template.render(project=project)
    with open(output_path, 'w') as f:
        f.write(html_content)