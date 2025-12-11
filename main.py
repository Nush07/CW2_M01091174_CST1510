from app.data.db import connect_database
from app.data.schema import (
    create_users_table,
    create_cyber_incidents_table,
    create_datasets_metadata_table,
    create_it_tickets_table,
    create_all_tables
)
from app.services.user_service import (
    register_user,
    login_user,
    migrate_users_from_file
)
from app.data.incidents import (
    insert_incident,
    get_all_incidents,
    update_incident_status,
    delete_incident,
    get_incidents_by_type_count,
    get_high_severity_by_status,
    get_incident_types_with_many_cases
)
from pathlib import Path
import pandas as pd

DATA_DIR = Path("DATA")

def main():
    print("="*60)
    print("Week 8: Database Demo")
    print("="*60)

    # Step 1: Connect & create tables
    conn = connect_database()
    create_all_tables(conn)
    conn.close()

    # Step 2: Migrate users from users.txt
    conn = connect_database()
    migrate_users_from_file(conn, DATA_DIR / "users.txt")
    conn.close()

    # Step 3: Test user registration & login
    success, msg = register_user("alice", "SecurePass123!", "analyst")
    print(msg)

    success, msg = login_user("alice", "SecurePass123!")
    print(msg)

    # Step 4: Test CRUD for incidents
    conn = connect_database()
    # Create
    incident_id = insert_incident(
        conn,
        "2024-11-05",
        "Phishing",
        "High",
        "Open",
        "Suspicious email detected",
        "alice"
    )
    print(f"Created incident #{incident_id}")

    # Read
    df_incidents = get_all_incidents(conn)
    print(f"Total incidents: {len(df_incidents)}")

    # Update
    rows_updated = update_incident_status(conn, incident_id, "Resolved")
    print(f"Incident #{incident_id} updated status to Resolved ({rows_updated} row affected)")

    # Delete
    rows_deleted = delete_incident(conn, incident_id)
    print(f"Incident #{incident_id} deleted ({rows_deleted} row affected)")

    conn.close()

    # Step 5: Analytical queries
    conn = connect_database()

    print("\nIncidents by Type:")
    print(get_incidents_by_type_count(conn))

    print("\nHigh Severity Incidents by Status:")
    print(get_high_severity_by_status(conn))

    print("\nIncident Types with Many Cases (>5):")
    print(get_incident_types_with_many_cases(conn, min_count=5))

    conn.close()
    print("\n✅ Week 8 demo completed successfully!")

if __name__ == "__main__":
    main()
