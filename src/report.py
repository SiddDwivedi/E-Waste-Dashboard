from jinja2 import Environment, FileSystemLoader
import os

def build_report(plot_paths, metrics):
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("report.html")
    html = template.render(plots=plot_paths, metrics=metrics)
    with open("templates/report.html", "w", encoding="utf-8") as f:
        f.write(html)