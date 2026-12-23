# ====================================================================================
#                             NOTES & REQUIREMENTS
# ====================================================================================

# Please run the requirements.txt file to make sure you have the correct Python modules installed
# See README.md for instructions on creating a Google Books API key, plus useage of dotenv

import requests # Used to work with API
import random # Used to randomise book selection

# dotenv used to obscure API key, see README.md for instructions
import os
from dotenv import load_dotenv
load_dotenv()

# Custom exceptions for managing user inputs
class ValueTooLow(Exception):
    pass
class ValueTooHigh(Exception):
    pass

# ====================================================================================
#                                   MAIN MENU
# ====================================================================================

def main_menu ():
    print("""
=====================================================================
                      Welcome to Reid's Reads
=====================================================================

[1] Get a book recommendation from me
[2] See more "Reid" results
[3] Exit

---------------------------------------------------------------------
""")

    try:

        main_menu_selection = int(input("Which option do you want to do? Input the relevant number: "))

        if main_menu_selection == 1:
            length_choice = length_menu()
            book_result(length_choice)
        elif main_menu_selection == 2:
            random_reids()
        elif main_menu_selection == 3:
            print("""
=====================================================================
                           Bye for now!
=====================================================================
""")
            exit()
        elif main_menu_selection < 1:
            raise ValueTooLow
        elif main_menu_selection > 3:
            raise ValueTooHigh
            
    except ValueError:
        print("\n** Please enter a valid number (1, 2, 3) **")
        main_menu()

    except ValueTooLow:
        print("\n** The number is too low. Please enter a valid number (1, 2, 3) **")
        main_menu()

    except ValueTooHigh:
        print("\n** The number is too high. Please enter a valid number (1, 2, 3) **")
        main_menu()

# ====================================================================================
#                                LENGTH SUBMENU
# ====================================================================================

def length_menu ():
    print("""

---------------------------------------------------------------------

[1] Long enough
[2] The book should be too heavy to commute with

[3] > Go back to Main Menu
[4] > Exit

---------------------------------------------------------------------

    """)

    try:

        length_menu_selection = int(input ("How long should it be? Input the relevant number: "))

        if length_menu_selection == 1:
            return 1
        elif length_menu_selection == 2:
            return 2
        elif length_menu_selection == 3:
            main_menu()
        elif length_menu_selection == 4:
            print("""
=====================================================================
                           Bye for now!
=====================================================================
""")
            exit()
        elif length_menu_selection < 1:
            raise ValueTooLow
        elif length_menu_selection > 4:
            raise ValueTooHigh

    except ValueError:
        print("\n** Please enter a valid number (1, 2, 3, 4) **")
        main_menu()

    except ValueTooLow:
        print("\n** The number is too low. Please enter a valid number (1, 2, 3, 4) **")
        main_menu()

    except ValueTooHigh:
        print("\n** The number is too high. Please enter a valid number (1, 2, 3, 4) **")
        main_menu()

# ====================================================================================
#                                BOOK RESULT
# ====================================================================================

def book_result (length_choice):

    print("""\n\n---------------------------------------------------------------------\n""")


    try:
        short_books = ["9781408891384", "9780142001806", "057506403X"] #ISBN codes for three of my favourite, normal-sized books
        long_books = ["9780575081390", "9780553902716", "9781408883440"] #ISBN codes for three of my favourite, massived books

        if length_choice == 1: # Used when the user selected "Long enough" from length_menu ()

            response = requests.get(f"https://www.googleapis.com/books/v1/volumes?q=isbn:{random.choice(short_books)}&key={os.getenv("api_key")}", timeout=5)
            response.raise_for_status()
            data = response.json()
            book = data["items"][0]["volumeInfo"]

            # Print the result to the terminal

            print("\nTitle:",book["title"])
            if "authors" in book:
                print("Author:",str(book["authors"])[2:-2])
            else:
                print("Author: Unknown")
            print("Published:",book["publishedDate"])
            print("Description:",book["description"])
            print("\n** Your recommendation has also been saved locally in a file called short_reid.txt **")

            # Also saves the result in a txt file locally

            with open("short_reid.txt", "w") as file:

                file.write(f"Title: {book['title']}\n")
                if "authors" in book:
                    file.write(f"Author: {str(book['authors'])[2:-2]}\n")
                else:
                    file.write("Author: Unknown\n")
                file.write(f"Published: {book['publishedDate']}\n")
                file.write(f"Description: {book['description']}")

        elif length_choice == 2: # Used when the user selected "The book should be too heavy to commute with" from length_menu ()

            response = requests.get(f"https://www.googleapis.com/books/v1/volumes?q=isbn:{random.choice(long_books)}&key={os.getenv("api_key")}", timeout=5)
            response.raise_for_status()
            data = response.json()
            book = data["items"][0]["volumeInfo"]

            # Print the result to the terminal

            print("\nTitle:",book["title"])
            if "authors" in book:
                print("Author:",str(book["authors"])[2:-2])
            else:
                print("Author: Unknown")
            print("Published:",book["publishedDate"])
            print("Description:",book["description"])
            print("\n** Your recommendation has also been saved locally in a file called long_reid.txt **")

            # Also saves the result in a txt file locally

            with open("long_reid.txt", "w") as file:

                file.write(f"Title: {book['title']}\n")
                if "authors" in book:
                    file.write(f"Author: {str(book['authors'])[2:-2]}\n")
                else:
                    file.write("Author: Unknown\n")
                file.write(f"Published: {book['publishedDate']}\n")
                file.write(f"Description: {book['description']}")

        print("""

---------------------------------------------------------------------

[1] > Go back to Main Menu
[2] > Exit

---------------------------------------------------------------------
""")

        try:
        
            book_result_selection = int(input ("What do you want to do now? Input the relevant number: "))

            if book_result_selection == 1:
                main_menu()
            elif book_result_selection == 2:
                print("""
=====================================================================
                           Bye for now!
=====================================================================
""")
                exit()
            elif book_result_selection < 1:
                raise ValueTooLow
            elif book_result_selection > 2:
                raise ValueTooHigh

        except ValueError:
            print("\n** Please enter a valid number (1, 2) **")
            main_menu()
        
        except ValueTooLow:
            print("\n** The number is too low. Please enter a valid number (1, 2) **")
            main_menu()
        
        except ValueTooHigh:
            print("\n** The number is too high. Please enter a valid number (1, 2) **")
            main_menu()

    except requests.exceptions.RequestException:
        print("\n** Sorry, there was an issue with the API, let's try again shall we? **")
        main_menu()

# ====================================================================================
#                              10 RANDOM REIDS
# ====================================================================================

def random_reids ():
    try:
        print("""

---------------------------------------------------------------------

Here's some books either by a Reid or somehow about a Reid. Enjoy!

---------------------------------------------------------------------
""")
        response = requests.get(f"https://www.googleapis.com/books/v1/volumes?q=reid&key={os.getenv("api_key")}", timeout=5)
        response.raise_for_status()
        data = response.json()

        with open("ten_reids.txt", "w") as file:

            for i in range(10):
                book = data["items"][i]["volumeInfo"]

                # Print the result to the terminal

                print("")
                print(i+1,"-",book["title"])
                if "authors" in book:
                    print("Author:",str(book["authors"])[2:-2])
                else:
                    print("Author: Unknown")
                print("Published:",book["publishedDate"])

                # Also saves the result in a txt file locally

                file.write(f"{i+1} - {book['title']}\n")
                if 'authors' in book:
                    file.write(f"Author: {str(book['authors'])[2:-2]}\n")
                else:
                    file.write("Author: Unknown\n")
                file.write(f"Published: {book['publishedDate']}\n\n")

        print("\n** Your recommendations have also been saved locally in a file called ten_reids.txt **")

        print("""

---------------------------------------------------------------------

[1] > Go back to Main Menu
[2] > Exit

---------------------------------------------------------------------
""")
        try:

            random_reids_selection = int(input ("What do you want to do now? "))

            if random_reids_selection == 1:
                main_menu()
            elif random_reids_selection == 2:
                print("""
=====================================================================
                           Bye for now!
=====================================================================
""")
                exit()
            elif random_reids_selection < 1:
                raise ValueTooLow
            elif random_reids_selection > 2:
                raise ValueTooHigh

        except ValueError:
            print("\n** Please enter a valid number (1, 2) **")
            main_menu()
                
        except ValueTooLow:
            print("\n** The number is too low. Please enter a valid number (1, 2) **")
            main_menu()
                
        except ValueTooHigh:
            print("\n** The number is too high. Please enter a valid number (1, 2) **")
            main_menu()

    except requests.exceptions.RequestException:
        print("\n** Sorry, there was an issue with the API, let's try again shall we? **")
        main_menu()

# ====================================================================================
#                               PROGRAM STARTS
# ====================================================================================

main_menu()