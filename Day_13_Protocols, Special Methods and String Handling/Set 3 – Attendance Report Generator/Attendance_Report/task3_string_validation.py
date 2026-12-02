
lines = [
    "L101|Asha|2024-03-01|P",
    "L102|Ravi|2024-03-02|A",
    "L103|Kumar|2024-03-03|P",
    "L104|Priya|2024-03-04",
    "L105|Arun|2024-03-05|X",
    "INVALID|John|2024-03-06|P"
]

for line in lines:

    parts = [value.strip() for value in line.split("|")]

    if len(parts) != 4:
        print("Malformed Record:", line)
        continue

    learner_id, name, date, status = parts

    if not learner_id.startswith("L") or not learner_id[1:].isdigit():
        print("Invalid Learner ID:", line)

    elif len(date) != 10 or date[4] != "-" or date[7] != "-":
        print("Invalid Date:", line)

    elif status not in ("P", "A"):
        print("Invalid Status:", line)

    else:
        print("Valid Record:", learner_id, name, date, status)
