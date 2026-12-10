import sqlite3

from client import chat

CATEGORIES = {"noise", "waste", "other"}

TOOL = {
    "type": "function",
    "function": {
        "name": "count_events",
        "description": "Count registered events by category",
        "parameters": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "enum": sorted(CATEGORIES)}
            },
            "required": ["category"],
        },
    },
}


def count_events(category):
    if not isinstance(category, str) or category not in CATEGORIES:
        raise ValueError("Invalid category")
    with sqlite3.connect(":memory:") as db:
        db.execute("create table events(category text)")
        db.executemany(
            "insert into events values (?)",
            [("noise",), ("noise",), ("waste",)],
        )
        return db.execute(
            "select count(*) from events where category = ?", (category,)
        ).fetchone()[0]


def dispatch(name, args):
    if name != "count_events" or not isinstance(args, dict) or set(args) != {"category"}:
        raise ValueError("Tool denied")
    return count_events(args["category"])


def run(question):
    messages = [
        {"role": "system", "content": "Use count_events for exact counts."},
        {"role": "user", "content": question},
    ]
    m = chat(messages, tools=[TOOL])
    calls = m.get("tool_calls", [])
    if len(calls) != 1:
        return {"error": "Expected one tool call; model may not support it reliably"}
    f = calls[0]["function"]
    value = dispatch(f["name"], f["arguments"])
    # Return the authoritative count, not a model-generated number.
    return {"category": f["arguments"]["category"], "count": value}


if __name__ == "__main__":
    print(run("How many noise events are registered?"))
