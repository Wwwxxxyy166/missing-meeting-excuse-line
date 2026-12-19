import os

# The excuse is a small paradox: a private meeting about attendance
# somehow overran the real, important meeting it was meant to protect.
# Keeping the wording plain makes it sound sheepish rather than rehearsed,
# and the final three words land the reversal without extra explanation.
ENTRY = """Sorry, I was in a meeting with myself about not missing important meetings, and it ran long."""
LIMIT = 20

assert 1 <= len(ENTRY.split()) <= LIMIT
assert "\n" not in ENTRY
assert ENTRY.endswith(".")

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
