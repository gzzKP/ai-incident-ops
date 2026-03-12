"""Thin wrapper that delegates to ``ai_incident_ops.generate_dataset``.

The real logic lives inside the package so that test code can import and
exercise it.  This file makes it convenient to call the script directly from
source without installing.
"""

from ai_incident_ops.generate_dataset import main


if __name__ == "__main__":
    main()
