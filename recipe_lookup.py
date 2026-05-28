import requests
import textwrap
import os
import random


API_URL = "https://www.themealdb.com/api/json/v1/1/search.php"
PAGE_SIZE = 10


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def display_header():
    clear_screen()

    print("╔═══════════════════════════════════╗")
    print("║      Recipe API Lookup App        ║")
    print("╚═══════════════════════════════════╝")
    print()


def fetch_meals(search_term):
    params = {"s": search_term}

    try:
        response = requests.get(API_URL, params=params, timeout=15)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print("The request timed out.")
        exit()
    except requests.exceptions.ConnectionError:
        print("Could not connect to the API.")
        exit()
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
        exit()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        exit()

    data = response.json()
    return data.get("meals")


def display_results(meals, start, page_size, search_term):
    end = start + page_size
    current_page = meals[start:end]

    clear_screen()
    print(f'Found {len(meals)} matching recipes for "{search_term}".\n')
    print("Matching Meals:")
    print("-" * 50)

    for index, meal in enumerate(current_page, start=start + 1):
        print(f"{index}. {meal['strMeal']}")

    print("-" * 50)


def get_results_choice():
    return input(
        "Choose a recipe number, N for next, P for previous, "
        "R for random, S for new search, or Q to quit: "
    ).strip().lower()


def display_recipe(meal):
    while True:
        clear_screen()

        print(f"Name: {meal['strMeal']}")
        print(f"Category: {meal['strCategory']}")
        print(f"Region: {meal['strArea']}")
        print("-" * 50)

        display_ingredients(meal)

        print("-" * 50)

        wrapped_instructions = textwrap.fill(
            meal["strInstructions"],
            width=80
        )

        print("Instructions:\n")
        print(wrapped_instructions)

        post_choice = input(
            "\nB - Back to results, S - New search, Q - Quit: "
        ).strip().lower()

        if post_choice in ["b", "s", "q"]:
            return post_choice

        input("Invalid choice. Press Enter to continue...")


def display_ingredients(meal):
    for i in range(1, 21):
        ingredient = meal.get("strIngredient" + str(i))
        measure = meal.get("strMeasure" + str(i))

        if ingredient and ingredient.strip():
            ingredient = ingredient.strip()
            measure = measure.strip() if measure else ""
            print(f"{ingredient:<25} {measure}")


def main():
    while True:
        display_header()

        print("Search TheMealDB.com for recipes by meal name.")
        search_term = input("Search for a meal: ")

        meals = fetch_meals(search_term)
        
        if not meals:
            input("No meals found. Press Enter to search again...")
            continue

        page_size = PAGE_SIZE
        start = 0
        new_search = False

        while not new_search:
            display_results(meals, start, page_size, search_term)
            end = start + page_size
            
            choice = get_results_choice()

            if choice == "q":
                clear_screen()
                print("Goodbye.")
                return

            elif choice == "s":
                new_search = True
                continue

            elif choice == "n":
                if end >= len(meals):
                    input("No more results. Press Enter to continue...")
                else:
                    start += page_size
                continue

            elif choice == "p":
                if start == 0:
                    input("You are already on the first page. Press Enter to continue...")
                else:
                    start -= page_size
                continue

            elif choice == "r":
                meal = random.choice(meals)

            elif choice.isdigit():
                selected_index = int(choice) - 1

                if 0 <= selected_index < len(meals):
                    meal = meals[selected_index]
                else:
                    input("Invalid recipe number. Press Enter to continue...")
                    continue

            else:
                input("Invalid choice. Press Enter to continue...")
                continue

            post_choice = display_recipe(meal)

            if post_choice == "b":
                continue

            elif post_choice == "s":
                new_search = True
                break

            elif post_choice == "q":
                clear_screen()
                print("\nGoodbye.\n")
                return

            else:
                input("Invalid choice. Press Enter to continue...")


if __name__ == "__main__":
    main()