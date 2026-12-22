days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
hours = [2.5, 3, 2, 3.5, 4, 6, 5]


def show_bar(label, average):
    bar = "#" * round(average * 2)
    print(f"{label:<9} {bar:<16} {average:.2f} h")


def show_days(label, value):
    names = []
    for day, usage in zip(days, hours):
        if usage == value:
            names.append(day)
    print(f"{label}: {', '.join(names)} ({value:.2f} h)")


def main():
    if len(hours) != len(days):
        raise SystemExit("Enter seven daily values from Monday through Sunday.")
    for value in hours:
        if type(value) not in (int, float) or not 0 <= value <= 24:
            raise SystemExit("Each day needs a number from 0 to 24 hours.")

    weekday = sum(hours[:5]) / 5
    weekend = sum(hours[5:]) / 2
    total = sum(hours)

    print("Weekday vs Weekend Screen Time Report")
    print("\nAverage per day (# = 30 minutes)")
    show_bar("Weekdays", weekday)
    show_bar("Weekends", weekend)

    print("\nWeekly usage")
    print(f"Total: {total:.2f} h")
    print(f"Daily average: {total / len(days):.2f} h")
    show_days("Highest", max(hours))
    show_days("Lowest", min(hours))


if __name__ == "__main__":
    main()
