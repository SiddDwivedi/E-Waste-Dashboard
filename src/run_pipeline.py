from data_processing import load_data, clean_data
from eda import plot_by_region, plot_trend, plot_material
from report import build_report

def run_pipeline():
    df = load_data("data/sample_e_waste.csv")
    df = clean_data(df)
    df.to_csv("data/sample_e_waste_clean.csv", index=False)
    print("✅ Data cleaned and saved.")

    plots = {
        "region": plot_by_region(df),
        "trend": plot_trend(df),
        "material": plot_material(df)
    }

    metrics = {
        "total_weight": round(df["weight_kg"].sum(), 2),
        "records": len(df)
    }

    build_report(plots, metrics)
    print("📄 Report generated successfully!")

if __name__ == "__main__":
    run_pipeline()