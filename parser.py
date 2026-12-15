def parse_event(payload):
    event_type = payload.get("type", "unknown")
    return {"status": "ok", "event": event_type}

if __name__ == "__main__":
    print(parse_event({"type": "deploy"}))
