import pandas as pd
import random
from datetime import datetime, timedelta

machines = [
    "Furnace 1",
    "Furnace 2",
    "Furnace 3",
    "Conveyor A",
    "Robot Cell 2",
    "Press Machine 4"
]

descriptions = [
    "Operator noticed abnormal temperature spike",
    "Burner valve failed to respond to PLC signal",
    "Sensor returned intermittent readings",
    "Robot stopped mid cycle",
    "Motor vibration increased suddenly",
    "Unexpected pressure drop detected"
]

severity_levels = ["low", "medium", "high"]

rows = []

for i in range(200):

    incident = {
        "incident_id": i,
        "timestamp": datetime.now() - timedelta(minutes=random.randint(0,50000)),
        "description": random.choice(descriptions),
        "machine": random.choice(machines),
        "severity": random.choice(severity_levels)
    }

    rows.append(incident)

df = pd.DataFrame(rows)

df.to_csv("data/incidents.csv", index=False)

print("Dataset created")