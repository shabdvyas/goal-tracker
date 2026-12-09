#!/usr/bin/env python3
"""Goal Tracker - set goals, log progress, see how close you are.
Usage: python3 goal_tracker.py --demo | add "Read 12 books" 12 | progress 1 3 | list
"""
import argparse, json, os
from datetime import date
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "goals.json")
def load():
    if os.path.exists(DATA):
        with open(DATA) as f: return json.load(f)
    return []
def save(items):
    with open(DATA, "w") as f: json.dump(items, f, indent=2)
def add_goal(title, target, unit="units"):
    items = load()
    items.append({"id": len(items)+1, "title": title, "target": float(target), "current": 0.0, "unit": unit, "created": str(date.today()), "achieved": False})
    save(items); print(f"Goal added: {title} - target {target} {unit}"); return items
def log_progress(goal_id, amount):
    items = load()
    for g in items:
        if g["id"] == goal_id:
            g["current"] += float(amount)
            if g["current"] >= g["target"]:
                g["current"] = g["target"]; g["achieved"] = True; print(f"Goal achieved: {g['title']}!")
            else:
                pct = g["current"]/g["target"]*100
                print(f"Progress: {g['title']} - {g['current']}/{g['target']} {g['unit']} ({pct:.0f}%)")
            save(items); return True
    print(f"No goal with id {goal_id}"); return False
def bar(pct, width=20):
    filled = int(pct/100*width); return "[" + "#" * filled + "-" * (width-filled) + "]"
def list_goals():
    items = load()
    if not items: print("No goals yet. Add one with: add <title> <target>"); return
    print("Your Goals"); print("-" * 55)
    for g in items:
        pct = g["current"]/g["target"]*100 if g["target"] else 0
        status = "ACHIEVED" if g["achieved"] else f"{pct:.0f}%"
        print(f"{g['id']}. {g['title']}")
        print(f"   {bar(pct)} {g['current']:.0f}/{g['target']:.0f} {g['unit']}  {status}")
def demo():
    if os.path.exists(DATA): os.remove(DATA)
    add_goal("Read 12 books", 12, "books")
    add_goal("Build 100 GitHub projects", 100, "projects")
    add_goal("Run 50 km this month", 50, "km")
    log_progress(1, 5); log_progress(2, 76); log_progress(3, 12); list_goals()
def interactive():
    while True:
        print("\n--- Goal Tracker ---")
        print("1. View goals  2. Add goal  3. Log progress  4. Exit")
        c = input("Choose: ").strip()
        if c == "1": list_goals()
        elif c == "2":
            t = input("Goal: ").strip()
            try: target = float(input("Target number: "))
            except ValueError: print("Enter a number."); continue
            unit = input("Unit [units]: ").strip() or "units"
            if t: add_goal(t, target, unit)
        elif c == "3":
            try: log_progress(int(input("Goal id: ")), float(input("Amount done: ")))
            except ValueError: print("Enter numbers.")
        elif c == "4": break
        else: print("Choose 1-4.")
def main():
    p = argparse.ArgumentParser(description="Goal Tracker")
    p.add_argument("--demo", action="store_true")
    p.add_argument("cmd", nargs="?", choices=["add", "list", "progress"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    if a.demo: demo()
    elif a.cmd == "add" and len(a.args) >= 2: add_goal(a.args[0], a.args[1], a.args[2] if len(a.args) > 2 else "units")
    elif a.cmd == "list": list_goals()
    elif a.cmd == "progress" and len(a.args) >= 2: log_progress(int(a.args[0]), float(a.args[1]))
    else: interactive()
if __name__ == "__main__": main()
