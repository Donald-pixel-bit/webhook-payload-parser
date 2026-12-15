def parse_event(payload):
    event_type = payload.get("type", "unknown")
    return {"status": "accepted", "event": event_type, "retries": 3}

if __name__ == "__main__":
    print(parse_event({"type": "deploy"}))
