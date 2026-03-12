import argparse
import logging
import sys
import time
from pathlib import Path
from typing import Optional

import pandas as pd

from ai_incident_ops.agents.classifier import classify_incident
from ai_incident_ops.agents.root_cause import root_cause
from ai_incident_ops.agents.summary import summarize

from ai_incident_ops.config import DATA_FILE, DB_FILE, PIPELINE_LIMIT
from ai_incident_ops.database.db import init_db
from ai_incident_ops.supervision.hallucination_check import detect_hallucination
from ai_incident_ops.supervision.json_validator import validate_json


logger = logging.getLogger(__name__)


def process_incidents(
    df: pd.DataFrame,
    conn,
    limit: Optional[int] = None,
    verbose: bool = True,
) -> None:
    """Walk through a dataframe of incidents and run the analysis chain.

    Results are stored in the provided database connection.

    Args:
        df: pandas DataFrame containing columns ``incident_id`` and
            ``description`` at minimum.
        conn: sqlite3 connection object (or any DB-API compatible object).
        limit: optional cap on number of rows to process (useful for dev/testing).
        verbose: if ``True`` print progress messages.
    """

    if limit and limit > 0:
        df = df.head(limit)

    for _, row in df.iterrows():
        incident_id = row["incident_id"]
        desc = row["description"]

        if verbose:
            logger.info(f"Processing incident %s", incident_id)

        start = time.time()

        try:
            c = classify_incident(desc)
            r = root_cause(desc)
            s = summarize(desc)

            json_error = not validate_json(r)
            hallucination = detect_hallucination(desc, r)

            conn.execute(
                "INSERT INTO results VALUES (?,?,?,?,?,?)",
                (incident_id, c, r, s, hallucination, json_error),
            )

            elapsed = round(time.time() - start, 2)
            if verbose:
                logger.info("Done in %ss", elapsed)

        except Exception as exc:  # noqa: BLE001
            logger.exception("Failed to process incident %s", incident_id)

    conn.commit()


def main(args=None):
    """Entry point for the pipeline script.

    This function can be called from the command line or imported from tests.
    """

    parser = argparse.ArgumentParser(description="Run the incident analysis pipeline.")
    parser.add_argument(
        "--data",
        type=Path,
        default=DATA_FILE,
        help="Path to the CSV file containing incidents.",
    )
    parser.add_argument(
        "--db", type=Path, default=DB_FILE, help="SQLite database file to use."
    )
    parser.add_argument(
        "--limit", type=int, default=PIPELINE_LIMIT, help="Maximum number of rows to process (0=all)."
    )
    parser.add_argument(
        "--quiet", action="store_true", help="Suppress progress logging."
    )

    parsed = parser.parse_args(args=args)

    level = logging.INFO
    if parsed.quiet:
        level = logging.WARNING

    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(message)s")

    logger.info("Loading dataset from %s", parsed.data)
    try:
        df = pd.read_csv(parsed.data)
    except Exception:
        logger.exception("Unable to read data file %s", parsed.data)
        sys.exit(1)

    logger.info("Total incidents in file: %s", len(df))

    conn = init_db(parsed.db)

    process_incidents(df, conn, limit=parsed.limit, verbose=not parsed.quiet)

    logger.info("Pipeline finished")


if __name__ == "__main__":
    main()
