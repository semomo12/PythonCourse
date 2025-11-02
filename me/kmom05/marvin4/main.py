#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OWL with a simple menu to start up with.
OWL doesnt do anything, just presents a menu with some choices.
You should add functinoality to OWL.
"""

import marvin1
import marvin2
import inventory
from inventory import pick, inventory, drop, swap
import emission_functions
def main():
    """
    Its an eternal loop, until q is pressed.
    It should check the choice done by the user and call a appropriate
    function.
    """
    owl_image = r"""
        __________
    / ___  ___ \
    / / @ \/ @ \ \
    \ \___/\___/ /\
    \____\/____/||
    /     /\\\\\//
    |     |\\\\\\
    \      \\\\\\
    \______/\\\\
        _||_||_
    """

    bag = []
    stop = False
    while not stop:
        print(chr(27) + "[2J" + chr(27) + "[;H")
        print(owl_image)
        print("Hello, I'm the OWL. I know it all. What can I do for you?")
        print("1) Present yourself to the OWL!")
        print("2) Convert the temperature in °C to fahrenheit!")
        print("3) Tell you which grade corresponds to your scores!")
        print("4) Help you to get the sum and average of your speeches!")
        print("5) Print a string where each character has been incremented by +1 and is separated by “-“.")
        print("6) Compare your numbers!")
        print("7) Validate,personalnumber.")
        print("8) Speak the 'robber language'!")
        print("9) Create the last four digits of a personal number!")
        print("10) Create an acronym")
        print("11) Reverse letters for you")
        print("12) Find all indexes")
        print("13) Find the country you are looking for!")
        print("14) Print how country's emissions have changed in percentage between two years.!")
        print("15) Print all the data for a country")
        print("q) Quit.")
        print(" ---Try out my 'inv' commands!---")

        choice = input("--->> ")

        if choice == "q":
            print("Bye, - and welcome back anytime!")
            stop = True

        elif choice == "1":
            marvin1.greet()

        elif choice == "2":
            marvin1.celsius_to_fahrenheit()

        elif choice == "3":
            marvin1.points_to_grade()

        elif choice == "4":
            marvin1.sum_and_average()

        elif choice == "5":
            marvin1.hyphen_string()

        elif choice == "6":
            marvin1.compare_numbers()

        elif choice == "7":
            marvin1.validate_ssn()

        elif choice == "8":
            marvin1.robber_language()

        elif choice == "9":
            print("\nOWL says:\n")
            birthdate = input("Enter your birthdate")
            personal_number = marvin2.create_ssn(birthdate)
            print(personal_number)

        elif choice == "10":
            print("\nOWL says:\n")
            acronym = input("write a word")
            new_string = marvin2.get_acronym(acronym)
            print(new_string)

        elif choice == "11":
            print("\nOWL says:\n")
            input_str = input("write a word")
            randomized_string = marvin2.randomize_string(input_str)
            print(f"{input_str} --> {randomized_string}")

        elif choice == "12":
            print("\nOWL says:\n")
            first_string = input("write a string")
            sub_string = input("write a substring to the first string")
            all_index = marvin2.find_all_indexes(first_string, sub_string)
            print(all_index)

        elif "inv pick" in choice:
            args = choice.split(" ")
            try:
                if len(args) == 3:
                    bag = pick(bag, args[2])
                    print(f"Added {args[2]} to the bag!")
                elif len(args) == 4:
                    element = args[2]
                    position = args[3]
                    bag = pick(bag, element, position)
                    print(f"added {element} in the bag at index {position}")
            except IndexError:
                print("Command is not valid! 'inv pick'.")

        elif choice == "inv":
            inventory(bag)

        elif "inv drop" in choice:
            args = choice.split(" ")
            if len(args) >2:
                bag = drop(bag, args[2])
            else:
                print("write something to drop")

        elif "inv swap" in choice:
            args = choice.split()
            swap(bag,args[2],args[3])

        elif choice == "13":
            print("\nOWL says:\n")
            search_word = input("Enter the name of the country: ")
            try:
                result = emission_functions.search_country(search_word)
                print(f"Following countries were found: {result}")
            except ValueError:
                print("Country does not exist!")

        elif choice == "14":
            print("\nOWL says:\n")
            input_call = input("Enter country, year1, year2 (comma separated): ")
            inp_list = input_call.split(',')
            country = inp_list[0]
            year1 = int(inp_list[1])
            year2 = int(inp_list[2])
            try:
                differens = emission_functions.get_country_change_for_years(country, year1, year2)
                print(f"{country}:{differens}%")
            except ValueError:
                print("Wrong year!")

        elif choice == "15":
            print("\nOWL says:\n")
            the_country = input("Enter a country: ")
            emission_functions.print_country_data(the_country, human = True)

        else:
            print("That is not a valid choice. You can only choose from the menu.")

        if not stop:
            input("\nPress enter to continue...")

if __name__ == "__main__":
    main()
