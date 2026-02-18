from datetime import datetime

TIME_FORMAT = "%I:%M %p"


def us_time_to_minutes(time_str: str) -> int:
    """Convert 'HH:MM AM/PM' → minutes since midnight."""
    try:
        dt = datetime.strptime(time_str.strip(), TIME_FORMAT)
        return dt.hour * 60 + dt.minute
    except ValueError:
        raise ValueError("Invalid time format. Use HH:MM AM/PM (example: 02:30 PM)")


def get_minutes_worked(start: str, end: str) -> int:
    """Return minutes worked between two times (supports overnight shifts)."""
    start_min = us_time_to_minutes(start)
    end_min = us_time_to_minutes(end)

    if end_min < start_min:  # overnight shift
        end_min += 24 * 60

    return end_min - start_min


def get_pay_rate() -> float:
    while True:
        try:
            return float(input("Enter hourly pay rate (example: 23.50): ").strip())
        except ValueError:
            print("Invalid number. Try again.\n")


def main():
    print("\n=== US Time Payslip Calculator ===\n")

    pay_rate = get_pay_rate()
    total_minutes = 0

    while True:
        print("\nDon't forget to include a comma in the entries!")
        entry = input(
            "\nEnter time range (HH:MM AM/PM,HH:MM AM/PM)\n"
            "or Q to finish: "
        ).strip()

        if entry.upper() == "Q":
            break

        try:
            start, end = entry.split(",")
            minutes = get_minutes_worked(start, end)
            total_minutes += minutes

            print(f"Added: {minutes / 60:.2f} hours")

        except ValueError as e:
            print(f"Error: {e}")

    total_hours = total_minutes / 60
    gross_pay = total_hours * pay_rate

    print("\n===== SUMMARY =====")
    print(f"Total hours worked: {total_hours:.2f}")
    print(f"Gross pay: ${gross_pay:.2f}")
    print("===================")


if __name__ == "__main__":
    main()
