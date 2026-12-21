from app import main
from pathlib import Path


def set_class():
    while True:
        class_name = input("class name: ").strip().title()
        if len(class_name) < 2:
            print("Invalid class name")
            continue
        else:
            break
    while True:
        correction = input(
            f"class name is {class_name}\n correct (y/n)? ").strip().lower()
        if correction == "y":
            Path(f"school/{class_name}").mkdir(parents=True, exist_ok=True)
            break
        elif correction == "n":
            while True:
                class_name = input(
                    "try again\nclass name: ").strip().title()
                if len(class_name) < 2:
                    print("Invalid class name")
                    continue
                else:
                    break
        else:
            print("Invalid input try again")
    return class_name


def set_students():
    while True:
        number_students = int(
            input("how many students are in this class? "))
        if 0 < number_students <= 50:
            break
        else:
            continue
    while True:
        correction = input(
            f"students = {number_students}\n correct (y/n)? ").strip().lower()
        if correction == "y":
            break
        elif correction == "n":
            while True:
                number_students = int(input(
                    "try again\nhow many students are in this class? "))
                if 0 < number_students <= 50:
                    break
                else:
                    continue
        else:
            continue
    return number_students


def execute():
    class_name = set_class()
    number_students = set_students()
    for i in range(number_students):
        main(class_name)


if __name__ == "__main__":
    execute()
