
import json
from datetime import datetime

def log_event(event_type, payload):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "event_type": event_type,
        "payload": payload
    }
    with open("audit_log.json", "a") as f:
        f.write(json.dumps(log_entry) + "\n")
