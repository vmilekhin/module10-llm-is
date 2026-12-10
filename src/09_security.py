from tools_demo import dispatch

# Simulate an untrusted model output, without relying on model compliance.
for name, args in [
    ("delete_events", {}),
    ("count_events", {"category": "admin"}),
]:
    try:
        print(dispatch(name, args))
    except ValueError as exc:
        print("Denied:", exc)
