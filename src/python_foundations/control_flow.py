"""Conditions, loops, and structural pattern matching exercises."""


def letter_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def factorial(number):
    if number < 0:
        raise ValueError("number cannot be negative")
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result


def fizz_buzz(limit):
    output = []
    for number in range(1, limit + 1):
        if number % 15 == 0:
            output.append("FizzBuzz")
        elif number % 3 == 0:
            output.append("Fizz")
        elif number % 5 == 0:
            output.append("Buzz")
        else:
            output.append(str(number))
    return output


def describe_command(command):
    match command.strip().lower().split():
        case ["quit" | "exit"]:
            return "stop"
        case ["open", filename]:
            return f"open:{filename}"
        case ["save"]:
            return "save:current"
        case ["save", filename]:
            return f"save:{filename}"
        case _:
            return "unknown"


def is_prime(candidate):
    if candidate < 2:
        return False
    divisor = 2
    while divisor * divisor <= candidate:
        if candidate % divisor == 0:
            return False
        divisor += 1
    return True


def multiplication_table(number, size=10):
    if size < 0:
        raise ValueError("size cannot be negative")
    return [number * factor for factor in range(1, size + 1)]
