# LifeLine - Emergency Assistance System

A desktop application that helps people act quickly in an emergency. The user picks the type of emergency (Medical, Fire, Accident, Theft or Other) and LifeLine instantly shows the correct helpline number, an important safety warning and step-by-step first-aid guidance. Incidents can also be reported, given a priority level using a rule-based decision tree, saved to a CSV file and analysed for patterns and hotspots.

Built for Computational Thinking and Programming (2026CSAE100), Bennett University - Milestone 2 and Experiential Learning Activities 3-7.

Disclaimer: LifeLine is an educational project. It does not contact emergency services and is not a substitute for professional help. In a real emergency, call 112 (or 108 / 101 / 100) directly.

## Why this project?

In a sudden emergency, panic makes it hard to remember helpline numbers or the right first-aid steps. Campus wardens also rarely have structured data about past incidents. LifeLine keeps verified numbers and safety steps one click away and turns logged incidents into simple insights.

## Features

- Instant help: helpline, responding service, warning and numbered steps for 5 emergency types
- Severity triage: 3 yes/no questions mapped to CRITICAL, HIGH, MEDIUM or LOW with a recommended action
- Incident reporting: validated form (type, name, location, description) with automatic date and time
- Persistent logging: reports are saved to emergency_reports.csv and shown again in the next session
- Colour-coded report table, with full details on double-click
- Data analysis: counts by type, priority and time of day, top locations, hotspot and urgent-case alerts
- Bar charts drawn on a Tkinter Canvas (no external libraries)
- One-click export of summary_report.txt
- Fault tolerance: a friendly error message instead of a crash if the CSV file is open in Excel

## How to run

Requirements: Python 3.8 or newer with Tkinter. No pip install is needed.
Tkinter comes with Python on Windows and macOS. On Ubuntu/Debian: sudo apt install python3-tk

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

   py main.py          (Windows)
   python3 main.py     (macOS / Linux)

4. To see the analysis quickly, open the Analysis tab and click "Load Sample Data" (adds 38 made-up demonstration reports).

## The four tabs

1. Get Help - choose an emergency type to see the helpline, warning and first-aid steps.
2. Report Emergency - fill in the form, answer 3 quick questions, check the priority and save the report.
3. View Reports - colour-coded table of all saved reports.
4. Analysis - summary table, two bar charts, key insights, sample data loader and summary export.

## How the triage works

Each emergency type has three questions with the same meaning:
- a = immediate threat to life
- b = serious escalation (injury, weapon, fast spread)
- c = vulnerability or worsening condition

The function find_priority(a, b, c) in logic.py maps all 8 answer combinations:

- a = Yes and (b or c) = Yes -> CRITICAL: call the helpline immediately and follow the safety steps
- a = Yes, b = No, c = No -> HIGH: call the helpline right now and move to a safe place
- a = No, b = Yes -> HIGH: call the helpline right now and move to a safe place
- a = No, b = No, c = Yes -> MEDIUM: call the helpline and inform the warden or security
- a = No, b = No, c = No -> LOW: inform the warden or security; call the helpline if it gets worse

A rule-based decision tree was chosen over machine learning because safety triage must be predictable and explainable, and there is no training data.

## Project structure

- main.py - the Tkinter window and all buttons (run this file)
- data.py - dictionaries with helplines, services, colours, triage questions and first-aid tips
- models.py - Emergency base class with 5 subclasses, and the Report class
- logic.py - decision tree, advice, time slots, analytics and insights
- storage.py - saving and reading the CSV files, sample data loader
- sample_reports.csv - 38 made-up demonstration reports (not real emergencies)
- emergency_reports.csv - saved reports (created automatically, not tracked in Git)
- summary_report.txt - exported summary (created automatically, not tracked in Git)

## Python concepts used

- Variables, dictionaries, lists and tuples
- Functions and modular design across 5 files
- Nested conditional statements (decision tree, advice, time slots)
- Loops and aggregation (analysis, tables, charts)
- Object-oriented programming: inheritance and polymorphism (Emergency subclasses override warning()), encapsulation (Report._priority with get_priority() / set_priority())
- File handling with the csv module
- Exception handling (OSError when saving or exporting)
- Tkinter GUI: Notebook, Treeview, Canvas and event callbacks
- datetime and os modules

## Limitations and future work

- Helpline numbers are India-specific (the 108 ambulance number varies by state).
- The app does not place calls or send alerts and has no GPS.
- The sample data is synthetic, so the insights it produces are for demonstration only.
- Saved reports contain names (personal data); a real system would need consent and access control.
- Planned: SMS/WhatsApp SOS, nearest hospital/police routing, voice-guided first aid, SQLite storage and automated tests.

## Team

- Aditya Mishra (Team Lead) - main.py: GUI, charts and integration
- Anay - logic.py: decision tree triage and analytics
- Adhitya Kumar Mishra - models.py: OOP class hierarchy and Report entity
- Abhay - data.py: helpline knowledge base and triage questions
- Mayank - storage.py: CSV persistence, sample dataset and testing

Section S25 / Batch B50, Bennett University, Academic Year 2026-27

## Acknowledgements

Python documentation (tkinter, csv, datetime, os) and Bennett University course material. Generative AI was consulted for code review and documentation formatting.
