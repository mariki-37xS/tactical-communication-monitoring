from datetime import datetime
import json

incidents = []

def create_incident(system, issue, priority):
    incident = {
        "incident_id": f"INC{len(incidents) + 1:04d}",
        "system": system,
        "issue": issue,
        "priority": priority,
        "status": "Open",
        "created_at": datetime.now().isoformat()
    }

    incidents.append(incident)
    return incident

def resolve_incident(incident_id):
    for incident in incidents:
        if incident["incident_id"] == incident_id:
            incident["status"] = "Resolved"
            return True
    return False

def display_incidents():
    print("\nINCIDENT MANAGEMENT REPORT")
    print("=" * 50)

    for incident in incidents:
        for key, value in incident.items():
            print(f"{key}: {value}")
        print("-" * 50)

def save_incidents():
    with open("incidents.json", "w") as file:
        json.dump(incidents, file, indent=4)

if __name__ == "__main__":
    create_incident(
        "Signal Relay",
        "Communication failure",
        "High"
    )

    create_incident(
        "Network Controller",
        "Performance degradation",
        "Medium"
    )

    resolve_incident("INC0002")
    display_incidents()
    save_incidents()
