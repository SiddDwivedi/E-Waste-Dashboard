import matplotlib.pyplot as plt
import os

PLOTS_DIR = "static/plots"
os.makedirs(PLOTS_DIR, exist_ok=True)

def plot_by_region(df):
    fig, ax = plt.subplots(figsize=(8, 5))
    df.groupby("region")["weight_kg"].sum().plot(kind="bar", ax=ax)
    ax.set_title("Total E-Waste by Region")
    plt.tight_layout()
    path = f"{PLOTS_DIR}/region.png"
    fig.savefig(path)
    plt.close(fig)
    return path

def plot_trend(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    df.groupby("month")["weight_kg"].sum().plot(ax=ax, marker='o')
    ax.set_title("Monthly Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path = f"{PLOTS_DIR}/trend.png"
    fig.savefig(path)
    plt.close(fig)
    return path

def plot_material(df):
    fig, ax = plt.subplots(figsize=(6, 6))
    df.groupby("material_type")["weight_kg"].sum().plot(kind="pie", autopct="%1.1f%%", ax=ax)
    ax.set_ylabel("")
    plt.tight_layout()
    path = f"{PLOTS_DIR}/material.png"
    fig.savefig(path)
    plt.close(fig)
    return path