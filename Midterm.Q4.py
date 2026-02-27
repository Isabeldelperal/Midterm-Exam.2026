def days_since_birthday(birthday):

    parts = birthday.split("-")
    birth_year = int(parts[2])

    current_year = 2026

    total_days = 0

    for year in range(birth_year + 1, current_year):

        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days
