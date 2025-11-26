import pandas as pd
import numpy as np

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df['collection_date'] = pd.to_datetime(df['collection_date'], errors='coerce')
    df['weight_kg'] = pd.to_numeric(df['weight_kg'], errors='coerce')
    df.dropna(subset=['collection_date', 'region', 'material_type'], inplace=True)
    df['weight_kg'] = df['weight_kg'].fillna(df['weight_kg'].median())
    df['region'] = df['region'].str.title().str.strip()
    df['year'] = df['collection_date'].dt.year
    df['month'] = df['collection_date'].dt.to_period('M').astype(str)
    return df 