import csv
import os
from models import Report

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_FOLDER, "emergency_reports.csv")
SAMPLE_FILE = os.path.join(BASE_FOLDER, "sample_reports.csv")
HEADINGS = ["Date", "Time", "Type", "Priority", "Name", "Location", "Description"]


def add_report(report):
    try:
        new_file = not os.path.exists(FILE_NAME)
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(HEADINGS)
            writer.writerow(report.to_row())
        return True
    except OSError:
        return False


def read_file(path):
    reports = []
    if not os.path.exists(path):
        return reports
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if len(row) == len(HEADINGS) and row[1][:2].isdigit():
                reports.append(Report(*row))
    return reports


def load_reports():
    return read_file(FILE_NAME)


def load_sample():
    if not os.path.exists(SAMPLE_FILE):
        return -1
    count = 0
    for report in read_file(SAMPLE_FILE):
        if add_report(report):
            count += 1
    return count
