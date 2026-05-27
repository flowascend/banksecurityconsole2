from datetime import timedelta


def add_trailing_zero(number: int) -> str:
    if number < 10:
        return "0" + str(number)
    return str(number)


def ftime(timedelta: timedelta) -> str:
    total_seconds = timedelta.total_seconds()
    h = int(total_seconds // 3600)
    m = add_trailing_zero(int((total_seconds % 3600) // 60))
    s = add_trailing_zero(int(total_seconds % 60))

    return f"{h}:{m}:{s}"