"""One line: the worst advice I actually followed, and its cost."""
# Confession in fragments, joined into a single line.
parts = [
    "My boss said 'ship it Friday — tests are for cowards.' I shipped. ",
    "I spent my honeymoon rolling back prod from a beach towel.",
]
line = "".join(parts)
assert len(line) <= 140
assert "\n" not in line
if __name__ == "__main__":
    print(line)
