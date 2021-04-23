import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ingestor import deduplicate_alerts

def test_deduplicate_alerts():
    raw_alerts = [
        "CPU load high",
        "Connection timed out",
        "CPU load high",
        "CPU load high",
        "Disk space normal"
    ]
    
    deduped = deduplicate_alerts(raw_alerts)
    
    assert len(deduped) == 3
    assert "CPU load high (Occurred 3 times)" in deduped
    assert "Connection timed out" in deduped
    assert "Disk space normal" in deduped
