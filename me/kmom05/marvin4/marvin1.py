#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OWL with a simple menu to start up with.
OWL doesnt do anything, just presents a menu with some choices.
You should add functinoality to OWL.
"""
from marvin2 import calculate_luhna_sum

def greet():
    """presentation"""
    name = input("What is your name? ")
    print("\nOWL says:\n")
    print(f"Hello {name} - your awesomeness!")
    print("What can OWL do for you?!")

def celsius_to_fahrenheit():
    """convert temperature"""
    temperature = float(input("Enter current temperature in °C, and press enter!"))
    print("\nOWL says:\n")
    temp_farenheit = (temperature * (9/5)) + 32
    temperature = round(temp_farenheit, 2)
    print(f" {temperature} Fahrenheit")

def points_to_grade():
    """Points to grade"""
    print("\nOWL says:\n")
    maxscore = float(input("Enter the maximum score you can get:"))
    scores = float(input("Enter how many scores did you get:"))
    score = scores / maxscore * 100
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    elif score < 60:
        grade = "F"
    print(f"your score: {grade}")

def sum_and_average():
    """sum and average of speeches"""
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

def hyphen_string():
    """hypen string"""
    user_input5 = input("Enter a string!")
    new_string= ""
    for i, char in enumerate(user_input5):
        new_string += char *(i +1) + "-"
    print(f"OWL says: {new_string[:-1]} ")

def compare_numbers():
    """compare numbers"""
    print("\nOWL says:\n")
    print("Enter two number. Type 'done' to exit!")
    number_inputt = None
    while True:
        user6_input = input("Enter a number: ")
        if user6_input.lower() == "done":
            print("The program ends!")
            break
        try:
            current_number = float(user6_input)
            if number_inputt is None:
                number_inputt = current_number
                print("Enter another number to start comparing!")
            else:
                if current_number > number_inputt:
                    print("larger!")
                elif current_number < number_inputt:
                    print("smaller!")
                else:
                    print("same!")
                number_inputt = current_number
        except ValueError:
            print("not a number!")

def validate_ssn():
    """validate personalnumber"""
    print("OWL says:")
    print("Enter your 'personalnumber'")
    ssn = input()
    p_number = ssn.replace("-", "")
    if len(p_number) != 10 and len(p_number) != 12:
        print("Not valid")
    else:
        if len(p_number) == 12:
            p_number = p_number[2:]
        total_sum = calculate_luhna_sum(p_number)
        if total_sum % 10 == 0:
            print("Valid")
        else:
            print("Not valid")

def robber_language():
    """robber language"""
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
