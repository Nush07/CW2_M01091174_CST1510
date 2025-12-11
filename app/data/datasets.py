# app/data/datasets.py
import pandas as pd
import os

DATA_DIR = os.path.dirname(__file__)

def load_cyber_data():
    path = os.path.join(DATA_DIR, "cyber_incident.csv")
    if not os.path.exists(path):
        return pd.DataFrame()  # empty dataframe if file missing
    return pd.read_csv(path)

def load_ds_data():
    path = os.path.join(DATA_DIR, "datasets.csv")
    if not os.path.exists(path):
        return pd.DataFrame()
    return pd.read_csv(path)

def load_it_data():
    path = os.path.join(DATA_DIR, "IT_tickets.csv")
    if not os.path.exists(path):
        return pd.DataFrame()
    return pd.read_csv(path)
