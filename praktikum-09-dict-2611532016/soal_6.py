schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

busiest_day = ""
busiest_count = 0
for day, courses in schedule.items():
    if len(courses) > busiest_count:
        busiest_day = day
        busiest_count = len(courses)
print(f"Busiest day: {busiest_day} ({busiest_count} courses)")

course = input("Course: ")
days = 0
for day, courses in schedule.items():
    if course in courses:
        days = days + 1
print(f"{course}: {days} days")