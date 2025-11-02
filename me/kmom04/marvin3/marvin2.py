#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OWL with a simple menu to start up with.
OWL doesnt do anything, just presents a menu with some choices.
You should add functinoality to OWL.
"""
import random

def create_ssn(birthdate):

    ''' receives the date of birth and creates three numbers '''
    personal_number = birthdate
    num1 = random.randint(0, 9)
    num2 = random.randint(0, 9)
    num3 = random.randint(0, 9)
    three_digits = f"{num1}{num2}{num3}"

    new_string = f"{birthdate}{three_digits}"
    sum_birthdate = calculate_luhna_sum(new_string)
    fourth_digit = (10 - (sum_birthdate  % 10)) % 10
    personal_number = f"{birthdate}-{three_digits}{fourth_digit}"
    return personal_number

def calculate_luhna_sum(new_string):
    """ creates the fourth digit """
    new_string = new_string.replace("-", "")
    sum_birthdate = 0
    for i, char in enumerate(new_string):
        numbers = int(char)
        if i % 2 == 0:
            numbers *= 2
            if numbers > 9:
                numbers = numbers // 10 + numbers % 10
        sum_birthdate += numbers
    return sum_birthdate

def get_acronym(acronym):
    """create an acronym"""
    word = ""
    for letter in acronym:
        if letter.isupper():
            word += letter
    return word

def randomize_string(input_str):
    """Blanda bokstäverna"""
    result = ""
    length = len(input_str)
    while length > 0:
        letters = random.randint(0, length - 1)
        result += input_str[letters]
        input_str = input_str[:letters] + input_str[letters + 1:]
        length -= 1
    return result

def find_all_indexes(first_string,sub_string):
    """ Find all indexes """
    result = ""
    start = 0
    while True:
        try:
            index = first_string.index(sub_string, start)
            if result:
                result += ","
            result += str(index)
            start = index + 1
        except ValueError:
            break
    return result
