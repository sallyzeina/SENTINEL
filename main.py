
from getpass import getpass

from analyzer import (
    analyze_password,
    calculate_strength,
    generate_recommendations
)

from generator import generate_password


def display_analysis():
    password = getpass("\nEnter a test password: ")

    results = analyze_password(password)
    strength = calculate_strength(password)
    recommendations = generate_recommendations(password)

    print("Length requirement met:", results["length_ok"])
    print("Character types:", results["character_types"])
    print("Common password:", results["is_common"])
    print("Estimated entropy:", results["estimated_entropy"], "bits")
    print("Strength score:", strength["score"], "/ 100")
    print("Strength rating:", strength["rating"])

    print("\nRecommendations:")

    for recommendation in recommendations:
        print("-", recommendation)


def display_generator():
    try:
        length = int(input("\nEnter desired password length: "))

        password = generate_password(length)

        print("\nYour generated password:")
        print(password)

        print("\nRemember to store it securely.")

    except ValueError as error:
        print("Invalid input:", error)


def main():
    while True:
        print("1. Analyze a password")
        print("2. Generate a secure password")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            display_analysis()

        elif choice == "2":
            display_generator()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
