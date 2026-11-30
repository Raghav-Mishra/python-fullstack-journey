raw_logs = [
    "  chai: 20 ",
    "INVALID_ENTRY",
    "lunch: 120",
    "",
    "  bus ticket: 45",
    "error_404",
    "  books: 350  "
]

new_logs = {}
for logs in raw_logs:
  if ":" in logs:
    parts = logs.split(":")
    items = parts[0].strip()
    price = int(parts[1].strip())
    new_logs[items] = price
    print(f"{items} -> {price}")

print(new_logs)
print(f"Total expenses = {sum(new_logs.values())}")