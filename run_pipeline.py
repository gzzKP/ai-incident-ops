import pandas as pd
import time

from agents.classifier import classify_incident
from agents.root_cause import root_cause
from agents.summary import summarize

from supervision.json_validator import validate_json
from supervision.hallucination_check import detect_hallucination

from database.db import init_db


print("Loading dataset...")
df = pd.read_csv("data/incidents.csv")

print(f"Total incidents: {len(df)}")

# LIMIT DATASET DURING DEVELOPMENT
df = df.head(5)

conn = init_db()

for i, row in df.iterrows():

    incident_id = row["incident_id"]
    desc = row["description"]

    print(f"\nProcessing incident {incident_id}")

    start = time.time()

    try:

        print("  Running classifier...")
        c = classify_incident(desc)

        print("  Running root cause analysis...")
        r = root_cause(desc)

        print("  Running summary...")
        s = summarize(desc)

        json_error = not validate_json(r)

        hallucination = detect_hallucination(desc, r)

        conn.execute(
            "INSERT INTO results VALUES (?,?,?,?,?,?)",
            (incident_id, c, r, s, hallucination, json_error)
        )

        elapsed = round(time.time() - start, 2)

        print(f"  Done in {elapsed}s")

    except Exception as e:

        print("  ERROR:", e)

conn.commit()

print("\nPipeline finished")
print("\nPipeline metrics")
print("Total processed:", len(df))