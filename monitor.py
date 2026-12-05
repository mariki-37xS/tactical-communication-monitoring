import random
from datetime import datetime

# Project 5: Tactical Communication Monitoring
# Educational simulation using fictional systems

systems = [
    "Communication Server",
    "Data Link Gateway",
    "Network Controller",
    "Signal Relay",
    "Backup Server"
]

def monitor_systems():
    print("=" * 50)
    print("TACTICAL COMMUNICATION MONITORING SYSTEM")
    print("=" * 50)
    print("Timestamp:", datetime.now())
    print("-" * 50)

    incidents = []

    for system in systems:
        status = random.choice([
            "ONLINE",
            "ONLINE",
            "DEGRADED",
            "OFFLINE"
        ])

        print(f"{system}: {status}")

        if status != "ONLINE":
            incidents.append((system, status))

    print("-" * 50)
    print("Total systems:", len(systems))
    print("Active incidents:", len(incidents))

    print("\nINCIDENT REPORT")

    for system, status in incidents:
        priority = "HIGH" if status == "OFFLINE" else "MEDIUM"
        print(f"{system} | {status} | Priority: {priority}")

    if not incidents:
        print("All systems operational.")

if __name__ == "__main__":
    monitor_systems()
