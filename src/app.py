# src/app.py
from flask import Flask, render_template, url_for
import os
import pandas as pd

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route('/')
def dashboard():
    # Look for cleaned CSV inside src/data
    data_path = os.path.join(os.path.dirname(__file__), "data", "sample_e_waste_clean.csv")

    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        # use actual column names in your cleaned CSV; adjust if needed
        metrics = {
            "Total Records": int(len(df)),
            "Average Weight (kg)": round(float(df["weight_kg"].mean()), 2) if "weight_kg" in df.columns else "N/A",
            "Unique Material Types": int(df["material_type"].nunique()) if "material_type" in df.columns else "N/A"
        }
    else:
        metrics = {"Error": "Run pipeline first!"}

    # collect plot filenames from src/static/plots
    plots_dir = os.path.join(os.path.dirname(__file__), "static", "plots")
    plots = []
    if os.path.exists(plots_dir):
        # we will pass names relative to static/ so templates use url_for('static', filename=...)
        for f in sorted(os.listdir(plots_dir)):
            if f.lower().endswith((".png", ".jpg", ".jpeg")):
                plots.append(f"plots/{f}")

    return render_template("dashboard.html", metrics=metrics, plots=plots)

if __name__ == "__main__":
    # run from src folder; debug True is fine for local dev
    app.run(debug=True)
