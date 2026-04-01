import csv
import os

FILE_NAME = "grades.csv"

def read_grades():
    if not os.path.exists(FILE_NAME):
        print("Error: grades.csv not found.")
        return []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        data = list(reader)

        if len(data) == 0:
            print("CSV is empty.")
            return []

        return data


def validate_data(data):
    total_weight = 0
    formative_weight = 0
    summative_weight = 0

    for row in data:
        score = float(row["score"])
        weight = float(row["weight"])
        group = row["group"]

        # Validate score
        if score < 0 or score > 100:
            print("Invalid score found.")
            return False

        total_weight += weight

        if group == "Formative":
            formative_weight += weight
        elif group == "Summative":
            summative_weight += weight

    # Validate weights
    if total_weight != 100:
        print("Total weight must be 100.")
        return False

    if formative_weight != 60:
        print("Formative must be 60.")
        return False

    if summative_weight != 40:
        print("Summative must be 40.")
        return False

    return True


def calculate_results(data):
    total_grade = 0
    formative_score = 0
    summative_score = 0

    failed_formatives = []
    highest_weight = 0

    for row in data:
        score = float(row["score"])
        weight = float(row["weight"])
        group = row["group"]
        name = row["assignment"]

        weighted_score = (score * weight) / 100
        total_grade += weighted_score

        if group == "Formative":
            formative_score += weighted_score

            if score < 50:
                if weight > highest_weight:
                    highest_weight = weight
                    failed_formatives = [name]
                elif weight == highest_weight:
                    failed_formatives.append(name)

        elif group == "Summative":
            summative_score += weighted_score

    GPA = (total_grade / 100) * 5.0

    # Pass condition
    status = "FAILED"
    if formative_score >= 30 and summative_score >= 20:
        status = "PASSED"

    return GPA, status, failed_formatives


def main():
    data = read_grades()
    if not data:
        return

    if not validate_data(data):
        return

    GPA, status, resubmissions = calculate_results(data)

    print(f"GPA: {GPA:.2f}")
    print(f"Final Status: {status}")

    if status == "FAILED" and resubmissions:
        print("Resubmit:")
        for item in resubmissions:
            print("-", item)


if __name__ == "__main__":
    main()
