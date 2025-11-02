#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OWL with a simple menu to start up with.
OWL doesnt do anything, just presents a menu with some choices.
You should add functinoality to OWL.
"""

OWL_IMAGE = r"""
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

"""
Its an eternal loop, until q is pressed.
It should check the choice done by the user and call a appropriate
function.
"""
STOP = False
while not STOP:
    print(chr(27) + "[2J" + chr(27) + "[;H")
    print(OWL_IMAGE)
    print("Hello, I'm the OWL. I know it all. What can I do for you?")
    print("1) Present yourself to the OWL!")
    print("2) OWl can convert the temperature in °C to fahrenheit!")
    print("3) OWL can tell you which grade corresponds to your scores!")
    print("4) OWL can help you to get the sum and average of your speeches!")
    print("5) OWL can print a string where each character has been incremented by +1 and is separated by “-“.")
    print("6) OWL can compare your numbers!")
    print("7) OWL can validate,personalnumber by using the 'Luhn-Algorithm'.")
    print("8) OWL can speak the 'robber language'!")
    print("q) Quit.")


    choice = input("--->> ")

    if choice == "q":
        print("Bye, - and welcome back anytime!")
        STOP = True

    elif choice == "1":
        name = input("What is your name? ")
        print("\nOWL says:\n")
        print(f"Hello {name} - your awesomeness!")
        print("What can OWL do for you?!")

    elif choice == "2":
        temperature = float(input("Enter current temperature in °C, and press enter!"))
        print("\nOWL says:\n")
        temp_farenheit = (temperature * (9/5)) + 32
        temperature = round(temp_farenheit, 2)
        print(f" {temperature} Fahrenheit")

    elif choice == "3":
        print("\nOWL says:\n")
        maxscore = float(input("Enter the maximum score you can get:"))
        scores = float(input("Enter how many scores did you get:"))
        score = scores / maxscore * 100
        if score >= 90:
            GRADE = "A"
        elif score >= 80:
            GRADE = "B"
        elif score >= 70:
            GRADE = "C"
        elif score >= 60:
            GRADE = "D"
        elif score < 60:
            GRADE = "F"

        print(f"your score: {GRADE}")

    elif choice == "4":
        total = 0
        count = 0

        while True:
            user4_numberss = input("Enter your number one at a time and press enter. When you're done, type 'done': ")
            if user4_numberss == "done":
                break
            try:
                number = float(user4_numberss)
                total += number
                count += 1
            except ValueError:
                print("Please enter a valid number! ")

        if count > 0:
            average = total / count
            print("\nOWL will tell you the sum and average of your numbers;\n")
            print(f"The sum of all numbers is {total:.2f} and the average is {average:.2f}")
        else:
            print("No number were entered.")

    elif choice == "5":
        user_input5 = input("Enter a string!")
        new_string= ""
        for i, char in enumerate(user_input5):
            new_string += char *(i +1) + "-"
        print(f"OWL says: {new_string[:-1]} ")



    elif choice == "6":
        print("\nOWL says:\n")
        print("Enter two number. Type 'done' to exit!")
        number_INPUT = None
        while True:
            user6_input = input("Enter a number: ")
            if user6_input.lower() == "done":
                print("The program ends!")
                break
            try:
                current_number = float(user6_input)
                if number_INPUT is None:
                    number_INPUT = current_number
                    print("Enter another number to start comparing!")
                else:
                    if current_number > number_INPUT:
                        print("larger!")
                    elif current_number < number_INPUT:
                        print("smaller!")
                    else:
                        print("same!")
                    number_INPUT = current_number
            except ValueError:
                print("not a number!")

    elif choice == "7":
        print("OWL says:")
        print("Enter your 'personalnumber'")
        user7_input = input()

        p_number = user7_input.replace("-", "")
        if len(p_number) != 10 and len(p_number) != 12:
            print("Not valid")
        else:
            if len(p_number) == 12:
                p_number = p_number[2:]
            total_sum = 0
            for i, char in enumerate(p_number):
                numberr = int(char)
                if i % 2 == 0:
                    numberr *= 2
                    if numberr > 9:
                        numberr = numberr // 10 + numberr % 10
                total_sum += numberr

            if total_sum % 10 == 0:
                print("Valid")
            else:
                print("Not valid")

    elif choice == "8":
        print("OWL says;")
        word = input("write a word:")
        vowels = "AEIOUYÅÄÖaeiouyåäö"
        result8 = ""
        for char in word:
            if char in vowels or not char.isalpha():
                result8 = result8 + char
            else:
                result8 = result8 + char + 'o' + char
        print("OWL translates your word into robber language:" , str(result8))


    else:
        print("That is not a valid choice. You can only choose from the menu.")


    if not STOP:
        input("\nPress enter to continue...")
