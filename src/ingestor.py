"""
Day 024 - AI Notification Summarizer
src/ingestor.py

Ingests logs, JSON, and CSV alerts and applies local pre-deduplication to save tokens.
"""

import csv
import json
from pathlib import Path
from collections import Counter
from typing import List, Dict

def deduplicate_alerts(alerts: List[str]) -> List[str]:
    """
    Groups identical or highly repetitive alerts.
    E.g. ["CPU at 90%", "CPU at 90%"] -> ["CPU at 90% (Occurred 2 times)"]
    """
    counts = Counter(alerts)
    deduped = []
    for alert, count in counts.items():
        if count > 1:
            deduped.append(f"{alert} (Occurred {count} times)")
        else:
            deduped.append(alert)
    return deduped

def ingest_file(file_path: Path) -> List[str]:
    """Ingests data from JSON, CSV, or raw LOG files and returns list of alert strings."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
        
    ext = file_path.suffix.lower()
    alerts = []
    
    if ext == ".json":
        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                # Expecting array of objects or strings
                for item in data:
                    if isinstance(item, dict):
                        # Flatten dictionary to string
                        alerts.append(", ".join(f"{k}: {v}" for k, v in item.items()))
                    else:
                        alerts.append(str(item))
            elif isinstance(data, dict):
                alerts.append(", ".join(f"{k}: {v}" for k, v in data.items()))
        except json.JSONDecodeError as e:
            print(f"⚠️ JSON parsing error: {e}")
            
    elif ext == ".csv":
        try:
            with open(file_path, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row:
                        alerts.append(", ".join(row))
        except Exception as e:
            print(f"⚠️ CSV parsing error: {e}")
            
    else: # Fallback to .log or raw text
        try:
            content = file_path.read_text(encoding="utf-8")
            # Split by line
            alerts = [line.strip() for line in content.splitlines() if line.strip()]
        except Exception as e:
            print(f"⚠️ Log parsing error: {e}")
            
    return deduplicate_alerts(alerts)
