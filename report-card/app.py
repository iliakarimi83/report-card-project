import csv
from datetime import datetime
from pathlib import Path


def set_name():
    while True:
        first_name = input("first name: ").strip().title()
        if not first_name.isalpha():
            print("name should be only alphabetic")
            continue
        elif len(first_name) <= 2:
            print("name cannot be under 2 characters")
            continue
        else:
            break
    while True:
        last_name = input("last name: ").strip().title()
        if not last_name.isalpha():
            print("name should be only alphabetic")
            continue
        elif len(last_name) <= 2:
            print("name cannot be under 2 characters")
            continue
        else:
            break
    while True:
        correct_name = input(
            f"your name is {first_name} {last_name}\nis this correct (y/n)? ").strip().lower()
        if correct_name == "y":
            break
        elif correct_name == "n":
            while True:
                first_name = input(
                    "try again\nfirst name: ").strip().title()
                if not first_name.isalpha():
                    print("name should be only alphabetic")
                    continue
                elif len(first_name) <= 2:
                    print("name cannot be under 2 characters")
                    continue
                else:
                    break
            while True:
                last_name = input("last name: ").strip().title()
                if not last_name.isalpha():
                    print("name should be only alphabetic")
                    continue
                elif len(last_name) <= 2:
                    print("name cannot be under 2 characters")
                    continue
                else:
                    break
        else:
            print("invalid input, try again")
            continue
    return first_name, last_name


def get_score(prompt):
    while True:
        score = float(input(prompt))
        if 0 <= score <= 20:
            return score
        else:
            print("you didn't enter a valid number")
            continue


def set_scores():
    scores = {}
    print("type finish when you're done")
    while True:
        subject = input("subject: ").strip().title()
        if subject.lower() == "finish":
            if not scores:
                print("no subject submitted")
                continue
            break
        elif len(subject) < 3:
            print("subject name cannot be under 3 characters")
        elif subject in scores:
            print("this subject already exists")
        elif subject.isdigit() or ("." in subject or "/" in subject):
            print("you can't set numbers for subject name")
        else:
            paper_score = get_score("paper score: ")
            class_score = get_score("class score: ")
            list_scores = [paper_score, class_score,
                           (paper_score + class_score) / 2]
            scores[subject] = list_scores
    return scores


def edit_scores(first_name, last_name, scores, class_name):
    while True:
        today = datetime.now()
        print("-" * 30)
        print(f"{first_name} {last_name}'s report card")
        print(f"Date = {today.strftime('%Y/%m/%d')}")
        if not scores:
            print("no subject")
        else:
            total = 0
            for subject, number in scores.items():
                print(f"{subject}: {number[2]:.2f}")
                total += number[2]
            average = total / len(scores)
            print(f"average: {average:.2f}")
        print("1.edit\n2.add\n3.remove\n4.exit")
        user_input = input("do you want to continue? ").strip().lower()
        if user_input in ("edit", "1"):
            if not scores:
                print("there is no subject to edit")
                continue
            else:
                while True:
                    subject = input(
                        "which subject you want to change: ").strip().title()
                    if subject not in scores:
                        print(
                            f"there is not any subject named {subject} in this report card")
                        continue
                    else:
                        while True:
                            user_decision = input(
                                "paper or class? ").strip().lower()
                            if user_decision == "paper":
                                paper_score = get_score(
                                    "new paper score: ")
                                list_scores = [paper_score, scores.get(subject)[1],
                                               (paper_score + scores.get(subject)[1]) / 2]
                                scores[subject] = list_scores
                                break
                            elif user_decision == "class":
                                class_score = get_score(
                                    "new class score: ")
                                list_scores = [scores.get(subject)[0], class_score, (scores.get(subject)[
                                    0] + class_score) / 2]
                                scores[subject] = list_scores
                                break
                            else:
                                print("Invalid Input")
                                continue
                        break
        elif user_input in ("add", "2"):
            while True:
                subject = input("new subject: ").strip().title()
                if len(subject) < 3:
                    print("subject cannot be under 3 characters")
                    continue
                elif subject in scores:
                    print("this subject already exists")
                    continue
                elif subject.isdigit() or ("." in subject or "/" in subject):
                    print("you can't set numbers for subject name")
                    continue
                else:
                    paper_score = get_score("paper score: ")
                    class_score = get_score("class score: ")
                    list_scores = [paper_score, class_score,
                                   (paper_score + class_score) / 2]
                    scores[subject] = list_scores
                    break
        elif user_input in ("remove", "3"):
            if not scores:
                print("no scores submitted")
                continue
            elif len(scores) == 1:
                print("only one subject remaining, you can't delete all")
                continue
            else:
                while True:
                    subject = input(
                        "which subject you want to remove: ").strip().title()
                    if subject not in scores:
                        print(
                            f"there is not any subject named {subject}  in this report card")
                        continue
                    else:
                        del scores[subject]
                        break

        elif user_input in ("exit", "4"):
            if not scores:
                print("you must have at least one subject to finish")
                continue
            else:
                path = Path("school") / class_name / \
                    f"{first_name} {last_name}'s report card.csv"
                path.parent.mkdir(parents=True, exist_ok=True)
                with open(path, "w",  newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(["first name:", first_name])
                    writer.writerow(["last name:", last_name])
                    writer.writerow(["date:", today.strftime("%Y/%m/%d")])
                    writer.writerow([])
                    writer.writerow(
                        ["", "subject", "paper", "class", "score"])
                    index = 0
                    for subject, number in scores.items():
                        index += 1
                        writer.writerow(
                            [index, subject, number[0], number[1], f"{number[2]:.2f}"])
                    writer.writerow(
                        ["average", "score:", f"{average:.2f}"])
                print("thank you")
                break
        else:
            print("Invalid input")
            continue


def main(class_name):
    first_name, last_name = set_name()
    scores = set_scores()
    edit_scores(first_name, last_name, scores, class_name)


if __name__ == "__main__":
    main("other")
