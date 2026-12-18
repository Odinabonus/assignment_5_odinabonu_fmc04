import json
from math import floor
def parse_line(line):
    line = line.strip()
    parts = line.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    
    name = parts[0].strip()
    minutes_text = parts[1].strip()

    if not minutes_text.isdigit():
        raise ValueError("minutes must be a whole number")
    minutes = int(minutes_text)
    if minutes < 1 or minutes > 180:
        raise ValueError("minutes must be from 1 to 180")
    row_entry = (name, minutes)
    return row_entry

def bonus_points(minutes):
    return floor(minutes / 30)

def load_totals(filename):
    try:
        with open(filename, "r") as file:
            total_map = json.load(file)
            return total_map
    except FileNotFoundError:
        return {}
totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as file:
        file.readline()

        for line in file:
            lines.append(line)

except FileNotFoundError:
    print("File today.csv not found")
    found = False


if found:
    accepted = 0
    rejected = 0
    today_minutes = 0
    errors = []

    for line_number, line in enumerate(lines, start=2):

        if not line.strip():
            continue

        try:
            member, minutes = parse_line(line)

            totals[member] = totals.get(member, 0) + minutes

            today_minutes += minutes
            accepted += 1

        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")

with open("errors.txt", "w") as file:
        for error in errors:
            file.write(error + "\n")

with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

with open("history.txt", "a") as file:
    file.write(
        f"{accepted} accepted, {rejected} rejected, "
        f"{today_minutes} minutes\n")

print(f"Accepted visits: {accepted}")
print(f"Rejected visits: {rejected}")

print(f"Accepted visits: {accepted}")
print(f"Rejected visits: {rejected}")

print(f"Minutes today: {today_minutes}")
print(f"Bonus points earned: {bonus_points(today_minutes)}")

print("Totals:")

if totals:
    for name, minutes in totals.items():
        print(f"    {name}: {minutes}")

    top_member = max(totals, key=totals.get)

    print(f"Top member: {top_member} ({totals[top_member]} minutes)")
else:
    print("    none")

        

  




