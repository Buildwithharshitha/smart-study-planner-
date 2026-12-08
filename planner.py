# Smart Study Planner
# Created by Harshitha Andhrapu
# A Python tool that prioritizes subjects by deadline and study hours.

tasks = []

print("Smart Study Planner")

while True:
    subject = input("Enter subject name (or type 'done' to finish): ")

    if subject.lower() == "done":
        break

    days_left = int(input("How many days are left until the deadline? "))
    hours_needed = int(input("How many study hours do you need? "))

    priority_score = hours_needed / days_left

    tasks.append({
        "subject": subject,
        "days_left": days_left,
        "hours_needed": hours_needed,
        "priority_score": priority_score
    })

tasks.sort(key=lambda task: task["priority_score"], reverse=True)

print("\nYour Study Priority Plan:")

for number, task in enumerate(tasks, start=1):
    hours_per_day = task["hours_needed"] / task["days_left"]

    if hours_per_day >= 1:
        urgency = "High priority"
    elif hours_per_day >= 0.5:
        urgency = "Medium priority"
    else:
        urgency = "Low priority"

    print(
        f"{number}. {task['subject']} — "
        f"{task['hours_needed']} hours needed, "
        f"{task['days_left']} days left, "
        f"study {hours_per_day:.1f} hours per day — "
        f"{urgency}"
    )