from app import main
from pathlib import Path


def set_class():
    print("welcome!")
    while True:
        class_name = input("class name: ").strip().title()
        if len(class_name) < 2:
            print("Invalid class name.")
        else:
            print("-" * 30)
            break
    while True:
        correction = input(
            f"class name is {class_name}\ncorrect (y/n)? ").strip().lower()
        if correction == "y":
            Path(f"school/{class_name}").mkdir(parents=True, exist_ok=True)
            break
        elif correction == "n":
            while True:
                class_name = input(
                    "new class name: ").strip().title()
                if len(class_name) < 2:
                    print("Invalid class name.")
                else:
                    break
        else:
            print("Invalid input, try again.")
        print("-" * 30)
    return class_name


def set_students(class_name):
    while True:
        number_students = int(
            input("how many students are in this class? "))
        if 0 < number_students <= 50:
            print("-" * 30)
            break
        else:
            print("Invalid input.")
    while True:
        print(f"class name: {class_name}")
        correction = input(
            f"students = {number_students}\ncorrect (y/n)? ").strip().lower()
        if correction == "y":
            print("-" * 30)
            break
        elif correction == "n":
            while True:
                number_students = int(input(
                    "try again\nhow many students are in this class? "))
                if 0 < number_students <= 50:
                    break
                else:
                    print("Invalid input.")
        else:
            print("Invalid input.")
        print("-" * 30)
    return number_students


def execute():
    class_name = set_class()
    number_students = set_students(class_name)
    for i in range(number_students):
        main(class_name)


if __name__ == "__main__":
    execute()
