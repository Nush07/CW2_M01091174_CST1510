import pandas as pd
from app.data.db import connect_database

def insert_incident(conn, date, type_, severity, status, desc, reported_by=None):
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO cyber_incidents
        (date, incident_type, severity, status, description, reported_by)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (date, type_, severity, status, desc, reported_by))
    conn.commit()
    return cur.lastrowid

def get_all_incidents(conn):
    df = pd.read_sql_query("SELECT * FROM cyber_incidents ORDER BY id DESC", conn)
    return df

def update_incident_status(conn, id_, status):
    cur = conn.cursor()
    cur.execute("UPDATE cyber_incidents SET status=? WHERE id=?", (status, id_))
    conn.commit()
    return cur.rowcount

def delete_incident(conn, id_):
    cur = conn.cursor()
    cur.execute("DELETE FROM cyber_incidents WHERE id=?", (id_,))
    conn.commit()
    return cur.rowcount
