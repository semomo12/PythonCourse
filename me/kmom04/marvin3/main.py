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
        print("2) OWl can convert the temperature in °C to fahrenheit!")
        print("3) OWL can tell you which grade corresponds to your scores!")
        print("4) OWL can help you to get the sum and average of your speeches!")
        print("5) OWL can print a string where each character has been incremented by +1 and is separated by “-“.")
        print("6) OWL can compare your numbers!")
        print("7) OWL can validate,personalnumber.")
        print("8) OWL can speak the 'robber language'!")
        print("9) OWL can create the last four digits of a personal number!")
        print("10) OWL can create an acronym")
        print("11) OWL can reverse letters for you")
        print("12) OWL can find all indexes")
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

        else:
            print("That is not a valid choice. You can only choose from the menu.")

        if not stop:
            input("\nPress enter to continue...")

if __name__ == "__main__":
    main()
