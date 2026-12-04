import tkinter as tk
from tkinter import ttk, messagebox
import os
from datetime import datetime

from data import emergency_types, colors, level_colors, questions, helplines
from models import Report
from logic import get_emergency, find_priority, get_advice, analyse, make_insights, make_summary_text, percent
from storage import HEADINGS, BASE_FOLDER, add_report, load_reports, load_sample


def show_help(choice):
    emergency = get_emergency(choice)
    if emergency is None:
        messagebox.showerror("Invalid choice", "Please choose a number from 1 to 5.")
        return
    type_label.config(text=emergency.title())
    number_label.config(text=emergency.number)
    service_label.config(text="Call: " + emergency.service)
    warning_label.config(text="Important: " + emergency.warning())
    tips_box.config(state="normal")
    tips_box.delete("1.0", "end")
    for i, step in enumerate(emergency.get_tips(), 1):
        tips_box.insert("end", str(i) + ".  " + step + "\n")
    tips_box.config(state="disabled")
    type_box.set(emergency.name)
    update_questions()


def go_to_report():
    notebook.select(tab2)


def update_questions(event=None):
    etype = type_box.get()
    if etype in questions:
        for label, text in zip(question_labels, questions[etype]):
            label.config(text=text)
    priority_label.config(text="")
    advice_label.config(text="")


def check_priority():
    etype = type_box.get()
    if etype not in questions:
        messagebox.showerror("Error", "Please select an emergency type first.")
        return None
    a = answers[0].get() == 1
    b = answers[1].get() == 1
    c = answers[2].get() == 1
    level = find_priority(a, b, c)
    priority_label.config(text="Priority: " + level, fg=level_colors[level])
    advice_label.config(text=get_advice(level, helplines[etype]))
    return level


def clear_form():
    name_entry.delete(0, "end")
    location_entry.delete(0, "end")
    desc_text.delete("1.0", "end")
    for a in answers:
        a.set(0)
    priority_label.config(text="")
    advice_label.config(text="")


def save_report():
    etype = type_box.get()
    name = name_entry.get().strip()
    location = location_entry.get().strip()
    desc = desc_text.get("1.0", "end").strip()

    if etype not in emergency_types.values():
        messagebox.showerror("Error", "Please select an emergency type.")
        return
    if name == "" or location == "" or desc == "":
        messagebox.showerror("Error", "Please fill in name, location and description.")
        return
    if not name.replace(" ", "").isalpha():
        messagebox.showerror("Error", "Name should contain only letters.")
        return

    level = check_priority()
    now = datetime.now()
    report = Report(now.strftime("%d-%m-%Y"), now.strftime("%H:%M:%S"), etype, level, name, location, desc)

    if not add_report(report):
        messagebox.showerror("Error", "Could not save the report. Close the file if it is open in Excel and try again.")
        return

    clear_form()
    refresh_all()
    messagebox.showinfo("Saved", "Emergency report saved with priority " + level + ".")
    notebook.select(tab3)


def load_table():
    table.delete(*table.get_children())
    reports = load_reports()
    for r in reversed(reports):
        table.insert("", "end", values=r.to_row(), tags=(r.get_priority(),))
    count_label.config(text="Total reports: " + str(len(reports)))


def open_row(event):
    selected = table.selection()
    if not selected:
        return
    values = table.item(selected[0], "values")
    report = Report(*values)
    messagebox.showinfo("Report details", report.details())


def draw_chart(canvas, data, title, bar_colors):
    canvas.delete("all")
    w = int(canvas["width"])
    h = int(canvas["height"])
    canvas.create_text(w / 2, 16, text=title, font=("Segoe UI", 11, "bold"))
    if sum(data.values()) == 0:
        canvas.create_text(w / 2, h / 2, text="No data yet", font=("Segoe UI", 11), fill="#757575")
        return
    biggest = max(data.values())
    left = 30
    top = 45
    bottom = h - 30
    slot = (w - 2 * left) / len(data)
    i = 0
    for name, value in data.items():
        x1 = left + i * slot + slot * 0.2
        x2 = left + (i + 1) * slot - slot * 0.2
        y1 = bottom - (bottom - top) * value / biggest
        canvas.create_rectangle(x1, y1, x2, bottom, fill=bar_colors.get(name, "#37474f"), outline="")
        canvas.create_text((x1 + x2) / 2, y1 - 10, text=str(value), font=("Segoe UI", 10, "bold"))
        canvas.create_text((x1 + x2) / 2, bottom + 14, text=name, font=("Segoe UI", 9))
        i += 1
    canvas.create_line(left, bottom, w - left, bottom)


def refresh_analysis():
    reports = load_reports()
    result = analyse(reports)
    total = result["total"]

    summary_table.delete(*summary_table.get_children())
    for name, count in result["by_type"].items():
        summary_table.insert("", "end", values=(name, count, str(percent(count, total)) + "%"))
    summary_table.insert("", "end", values=("Total", total, "100%" if total > 0 else "0%"), tags=("total",))

    draw_chart(type_chart, result["by_type"], "Reports by emergency type", colors)
    draw_chart(slot_chart, result["by_slot"], "Reports by time of day", {})

    insights_box.config(state="normal")
    insights_box.delete("1.0", "end")
    for line in make_insights(result):
        insights_box.insert("end", "- " + line + "\n\n")
    insights_box.config(state="disabled")


def refresh_all():
    load_table()
    refresh_analysis()


def on_tab_change(event):
    refresh_all()


def use_sample():
    ok = messagebox.askyesno("Load sample data", "This adds 38 demonstration reports to your records. Continue?")
    if not ok:
        return
    count = load_sample()
    if count == -1:
        messagebox.showerror("Error", "sample_reports.csv was not found in the project folder.")
        return
    refresh_all()
    messagebox.showinfo("Done", str(count) + " sample reports added.")


def export_summary():
    reports = load_reports()
    if len(reports) == 0:
        messagebox.showerror("Error", "There are no reports to summarise yet.")
        return
    path = os.path.join(BASE_FOLDER, "summary_report.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(make_summary_text(reports))
    except OSError:
        messagebox.showerror("Error", "Could not write the summary file.")
        return
    messagebox.showinfo("Summary saved", "Saved as summary_report.txt in the project folder.")


root = tk.Tk()
root.title("Emergency Assistance System - LifeLine")
root.geometry("1080x740")
root.minsize(1000, 700)

header = tk.Frame(root, bg="#b71c1c")
header.pack(fill="x")
tk.Label(header, text="EMERGENCY ASSISTANCE SYSTEM", bg="#b71c1c", fg="white",
         font=("Segoe UI", 20, "bold")).pack(pady=(10, 0))
tk.Label(header, text="Ambulance 108   |   Fire 101   |   Police 100   |   National Emergency 112",
         bg="#b71c1c", fg="#ffcdd2", font=("Segoe UI", 11)).pack(pady=(0, 10))

style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook.Tab", font=("Segoe UI", 11, "bold"), padding=(18, 8))
style.configure("Treeview", rowheight=26, font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

tab1 = tk.Frame(notebook, bg="white")
tab2 = tk.Frame(notebook, bg="white")
tab3 = tk.Frame(notebook, bg="white")
tab4 = tk.Frame(notebook, bg="white")
notebook.add(tab1, text="Get Help")
notebook.add(tab2, text="Report Emergency")
notebook.add(tab3, text="View Reports")
notebook.add(tab4, text="Analysis")

left = tk.Frame(tab1, bg="white")
left.pack(side="left", fill="y", padx=15, pady=15)
tk.Label(left, text="Select emergency type", bg="white", font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 10))
for num, name in emergency_types.items():
    tk.Button(left, text=str(num) + ".  " + name, width=18, height=2, font=("Segoe UI", 12, "bold"),
              bg=colors[name], fg="white", activebackground=colors[name], activeforeground="white",
              relief="flat", cursor="hand2", command=lambda n=num: show_help(n)).pack(pady=5)

right = tk.Frame(tab1, bg="#f5f5f5")
right.pack(side="left", fill="both", expand=True, padx=(0, 15), pady=15)

report_button = tk.Button(right, text="Report this emergency", font=("Segoe UI", 11, "bold"), bg="#b71c1c",
                          fg="white", relief="flat", padx=15, pady=6, cursor="hand2", command=go_to_report)
report_button.pack(side="bottom", pady=10)

type_label = tk.Label(right, text="Select an emergency type to begin", bg="#f5f5f5", font=("Segoe UI", 18, "bold"))
type_label.pack(pady=(20, 0))
number_label = tk.Label(right, text="", bg="#f5f5f5", fg="#b71c1c", font=("Segoe UI", 48, "bold"))
number_label.pack()
service_label = tk.Label(right, text="", bg="#f5f5f5", font=("Segoe UI", 13))
service_label.pack()
warning_label = tk.Label(right, text="", bg="#fff3e0", fg="#e65100", font=("Segoe UI", 11, "bold"),
                         wraplength=600, padx=10, pady=6)
warning_label.pack(pady=(10, 0))
tk.Label(right, text="What to do right now", bg="#f5f5f5", font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=20, pady=(12, 0))
tips_box = tk.Text(right, wrap="word", font=("Segoe UI", 12), height=8, bd=0, bg="#f5f5f5",
                   state="disabled", padx=10, pady=8, spacing3=10)
tips_box.pack(fill="both", expand=True, padx=15)

form = tk.Frame(tab2, bg="white")
form.pack(padx=40, pady=15, fill="x")
form.columnconfigure(1, weight=1)

tk.Label(form, text="Report an emergency", bg="white", font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))

tk.Label(form, text="Emergency type", bg="white", font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w", pady=5)
type_box = ttk.Combobox(form, values=list(emergency_types.values()), state="readonly", font=("Segoe UI", 11))
type_box.grid(row=1, column=1, sticky="ew", pady=5, padx=(15, 0))
type_box.bind("<<ComboboxSelected>>", update_questions)

tk.Label(form, text="Your name", bg="white", font=("Segoe UI", 11)).grid(row=2, column=0, sticky="w", pady=5)
name_entry = tk.Entry(form, font=("Segoe UI", 11), relief="solid", bd=1)
name_entry.grid(row=2, column=1, sticky="ew", pady=5, padx=(15, 0), ipady=3)

tk.Label(form, text="Location", bg="white", font=("Segoe UI", 11)).grid(row=3, column=0, sticky="w", pady=5)
location_entry = tk.Entry(form, font=("Segoe UI", 11), relief="solid", bd=1)
location_entry.grid(row=3, column=1, sticky="ew", pady=5, padx=(15, 0), ipady=3)

tk.Label(form, text="Description", bg="white", font=("Segoe UI", 11)).grid(row=4, column=0, sticky="nw", pady=5)
desc_text = tk.Text(form, font=("Segoe UI", 11), height=3, relief="solid", bd=1, wrap="word")
desc_text.grid(row=4, column=1, sticky="ew", pady=5, padx=(15, 0))

qframe = tk.LabelFrame(form, text=" Priority check (answer 3 quick questions) ", bg="white", font=("Segoe UI", 10, "bold"), padx=10, pady=5)
qframe.grid(row=5, column=0, columnspan=2, sticky="ew", pady=8)
qframe.columnconfigure(0, weight=1)

answers = []
question_labels = []
for i in range(3):
    var = tk.IntVar(value=0)
    answers.append(var)
    label = tk.Label(qframe, text="Select an emergency type first", bg="white", font=("Segoe UI", 11), anchor="w")
    label.grid(row=i, column=0, sticky="w", pady=2)
    question_labels.append(label)
    tk.Radiobutton(qframe, text="Yes", variable=var, value=1, bg="white", font=("Segoe UI", 10)).grid(row=i, column=1, padx=8)
    tk.Radiobutton(qframe, text="No", variable=var, value=0, bg="white", font=("Segoe UI", 10)).grid(row=i, column=2, padx=8)

result_frame = tk.Frame(form, bg="white")
result_frame.grid(row=6, column=0, columnspan=2, sticky="w")
priority_label = tk.Label(result_frame, text="", bg="white", font=("Segoe UI", 14, "bold"))
priority_label.pack(side="left")
advice_label = tk.Label(result_frame, text="", bg="white", font=("Segoe UI", 11))
advice_label.pack(side="left", padx=15)

buttons = tk.Frame(form, bg="white")
buttons.grid(row=7, column=0, columnspan=2, sticky="w", pady=10)
tk.Button(buttons, text="Check Priority", font=("Segoe UI", 11, "bold"), bg="#1565c0", fg="white", relief="flat",
          padx=18, pady=6, cursor="hand2", command=check_priority).pack(side="left")
tk.Button(buttons, text="Save Report", font=("Segoe UI", 11, "bold"), bg="#b71c1c", fg="white", relief="flat",
          padx=20, pady=6, cursor="hand2", command=save_report).pack(side="left", padx=10)
tk.Button(buttons, text="Clear", font=("Segoe UI", 11), bg="#e0e0e0", relief="flat",
          padx=20, pady=6, cursor="hand2", command=clear_form).pack(side="left")

top = tk.Frame(tab3, bg="white")
top.pack(fill="x", padx=15, pady=(15, 5))
count_label = tk.Label(top, text="Total reports: 0", bg="white", font=("Segoe UI", 12, "bold"))
count_label.pack(side="left")
tk.Label(top, text="Double-click a row to see full details", bg="white", fg="#757575", font=("Segoe UI", 10)).pack(side="left", padx=20)
tk.Button(top, text="Refresh", font=("Segoe UI", 10, "bold"), bg="#e0e0e0", relief="flat",
          padx=15, pady=4, cursor="hand2", command=load_table).pack(side="right")

table_frame = tk.Frame(tab3, bg="white")
table_frame.pack(fill="both", expand=True, padx=15, pady=(5, 15))
table = ttk.Treeview(table_frame, columns=HEADINGS, show="headings")
widths = [90, 75, 85, 85, 120, 140, 300]
for h, w in zip(HEADINGS, widths):
    table.heading(h, text=h)
    table.column(h, width=w, anchor="w")
table.tag_configure("CRITICAL", background="#ffcdd2")
table.tag_configure("HIGH", background="#ffe0b2")
table.tag_configure("MEDIUM", background="#fff9c4")
table.tag_configure("LOW", background="#c8e6c9")
scroll = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
table.configure(yscrollcommand=scroll.set)
table.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")
table.bind("<Double-1>", open_row)

atop = tk.Frame(tab4, bg="white")
atop.pack(fill="x", padx=15, pady=(12, 5))
tk.Label(atop, text="Data Analysis", bg="white", font=("Segoe UI", 14, "bold")).pack(side="left")
tk.Button(atop, text="Export Summary", font=("Segoe UI", 10, "bold"), bg="#b71c1c", fg="white", relief="flat",
          padx=14, pady=4, cursor="hand2", command=export_summary).pack(side="right")
tk.Button(atop, text="Load Sample Data", font=("Segoe UI", 10, "bold"), bg="#1565c0", fg="white", relief="flat",
          padx=14, pady=4, cursor="hand2", command=use_sample).pack(side="right", padx=8)

abody = tk.Frame(tab4, bg="white")
abody.pack(fill="both", expand=True, padx=15, pady=(0, 10))

aleft = tk.Frame(abody, bg="white")
aleft.pack(side="left", fill="both", expand=True)
summary_table = ttk.Treeview(aleft, columns=("Type", "Count", "Percent"), show="headings", height=6)
for col, w in zip(("Type", "Count", "Percent"), (140, 80, 90)):
    summary_table.heading(col, text=col)
    summary_table.column(col, width=w, anchor="w")
summary_table.tag_configure("total", background="#eeeeee")
summary_table.pack(fill="x", pady=(0, 10))
tk.Label(aleft, text="Key insights", bg="white", font=("Segoe UI", 12, "bold")).pack(anchor="w")
insights_box = tk.Text(aleft, wrap="word", font=("Segoe UI", 10), height=10, width=44, bd=0, bg="#f5f5f5",
                       state="disabled", padx=10, pady=8)
insights_box.pack(fill="both", expand=True, pady=(4, 0))

aright = tk.Frame(abody, bg="white")
aright.pack(side="left", padx=(15, 0))
type_chart = tk.Canvas(aright, width=500, height=225, bg="white", highlightthickness=1, highlightbackground="#e0e0e0")
type_chart.pack(pady=(0, 8))
slot_chart = tk.Canvas(aright, width=500, height=225, bg="white", highlightthickness=1, highlightbackground="#e0e0e0")
slot_chart.pack()

notebook.bind("<<NotebookTabChanged>>", on_tab_change)

refresh_all()
root.mainloop()
