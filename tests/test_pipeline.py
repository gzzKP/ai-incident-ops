import sqlite3

import pandas as pd
from ai_incident_ops.run_pipeline import main


def test_pipeline_end_to_end(tmp_path, monkeypatch):
    # prepare a small dataset
    df = pd.DataFrame(
        [
            {"incident_id": 1, "description": "Test incident"},
            {"incident_id": 2, "description": "Another incident"},
        ]
    )

    csv_file = tmp_path / "incidents.csv"
    df.to_csv(csv_file, index=False)

    db_file = tmp_path / "results.db"

    # monkeypatch the llm.chat function to avoid external calls
    def fake_chat(prompt: str, model=None):
        if "Classify" in prompt:
            return '{"classification":"Mechanical Failure"}'
        if "root cause" in prompt:
            return '{"root_cause":"foo","confidence":99,"recommended_action":"do something"}'
        if "Summarize" in prompt:
            return "summary text"
        return ""

    monkeypatch.setattr("ai_incident_ops.agents.llm.chat", fake_chat)

    # call main with our temporary paths
    main(["--data", str(csv_file), "--db", str(db_file), "--limit", "0", "--quiet"])

    # verify results were written to the sqlite database
    conn = sqlite3.connect(db_file)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM results")
    count = cur.fetchone()[0]
    assert count == len(df)
