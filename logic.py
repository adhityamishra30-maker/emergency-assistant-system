from datetime import datetime
from data import emergency_types, levels
from models import all_emergencies


def get_emergency(choice):
    if choice in all_emergencies:
        return all_emergencies[choice]
    return None


def find_priority(a, b, c):
    if a:
        if b or c:
            return "CRITICAL"
        else:
            return "HIGH"
    else:
        if b:
            return "HIGH"
        else:
            if c:
                return "MEDIUM"
            else:
                return "LOW"


def get_advice(level, number):
    if level == "CRITICAL":
        return "Call " + number + " immediately and follow the safety steps."
    elif level == "HIGH":
        return "Call " + number + " right now and move to a safe place."
    elif level == "MEDIUM":
        return "Call " + number + " and inform the warden or security."
    else:
        return "Inform the warden or security. Call " + number + " if it gets worse."


def time_slot(time_text):
    hour = int(time_text[:2])
    if 5 <= hour < 12:
        return "Morning"
    elif 12 <= hour < 17:
        return "Afternoon"
    elif 17 <= hour < 21:
        return "Evening"
    else:
        return "Night"


def percent(part, total):
    if total == 0:
        return 0
    return round(part * 100 / total, 1)


def top_item(counts):
    best = None
    for key in counts:
        if best is None or counts[key] > counts[best]:
            best = key
    return best


def analyse(reports):
    by_type = {}
    for name in emergency_types.values():
        by_type[name] = 0
    by_priority = {}
    for level in levels:
        by_priority[level] = 0
    by_slot = {"Morning": 0, "Afternoon": 0, "Evening": 0, "Night": 0}
    by_location = {}

    for r in reports:
        if r.etype in by_type:
            by_type[r.etype] += 1
        by_priority[r.get_priority()] += 1
        by_slot[time_slot(r.time)] += 1
        place = r.location.strip().title()
        if place in by_location:
            by_location[place] += 1
        else:
            by_location[place] = 1

    total = len(reports)
    urgent = by_priority["CRITICAL"] + by_priority["HIGH"]
    ranked = sorted(by_location.items(), key=lambda item: item[1], reverse=True)

    result = {}
    result["total"] = total
    result["by_type"] = by_type
    result["by_priority"] = by_priority
    result["by_slot"] = by_slot
    result["top_locations"] = ranked[:3]
    result["urgent_percent"] = percent(urgent, total)
    result["top_type"] = top_item(by_type)
    result["top_slot"] = top_item(by_slot)
    return result


def make_insights(result):
    total = result["total"]
    if total == 0:
        return ["No reports yet. Save a report or load the sample data to see the analysis."]

    lines = []
    top_type = result["top_type"]
    type_percent = percent(result["by_type"][top_type], total)
    lines.append("Most reported emergency: " + top_type + " (" + str(type_percent) + "% of all reports).")
    lines.append("Busiest time of day: " + result["top_slot"] + ".")
    lines.append(str(result["urgent_percent"]) + "% of reports are Critical or High priority.")

    place, count = result["top_locations"][0]
    lines.append("Most reports came from: " + place + " (" + str(count) + " reports).")

    if count >= 3:
        lines.append("ALERT: " + place + " is a hotspot. Increase safety checks there.")
    if result["urgent_percent"] >= 40:
        lines.append("ALERT: many urgent cases. Keep first-aid kits and staff ready.")
    lines.append("Suggestion: keep security and first-aid help ready during the " + result["top_slot"].lower() + ".")
    return lines


def make_summary_text(reports):
    result = analyse(reports)
    total = result["total"]
    text = "EMERGENCY ASSISTANCE SYSTEM - SUMMARY REPORT\n"
    text += "Generated on: " + datetime.now().strftime("%d-%m-%Y %H:%M") + "\n"
    text += "Total reports: " + str(total) + "\n\n"

    text += "Reports by type\n"
    for name, count in result["by_type"].items():
        text += "  " + name.ljust(12) + str(count).rjust(4) + "   " + str(percent(count, total)) + "%\n"

    text += "\nReports by priority\n"
    for level, count in result["by_priority"].items():
        text += "  " + level.ljust(12) + str(count).rjust(4) + "   " + str(percent(count, total)) + "%\n"

    text += "\nReports by time of day\n"
    for slot, count in result["by_slot"].items():
        text += "  " + slot.ljust(12) + str(count).rjust(4) + "   " + str(percent(count, total)) + "%\n"

    text += "\nTop locations\n"
    for place, count in result["top_locations"]:
        text += "  " + place.ljust(22) + str(count) + "\n"

    text += "\nKey insights\n"
    for line in make_insights(result):
        text += "  - " + line + "\n"
    return text
