#!/usr/bin/env python3

"""
19757629c8641023e3c601e5c6212e40
python
lab4
v4
semh24
2024-11-06 23:48:03
v4.0.0 (2019-03-05)

Generated 2024-11-07 00:48:03 by dbwebb lab-utility v4.0.0 (2019-03-05).
https://github.com/dbwebb-se/lab
"""

from dbwebb import Dbwebb


# pylint: disable=invalid-name

dbwebb = Dbwebb()
dbwebb.ready_to_begin()



# ==========================================================================
# Lab 4 - python
#
# "In these exercises we will take a look into lists."
#



# --------------------------------------------------------------------------
# Section 1. List basics
#
#
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.1 (1 points)
#
# Concatenate the two lists [Whitaker, butterfly] and [Depp, drums].
#
# Answer with your list.
#
# Write your code below and put the answer into the variable ANSWER.
#

my_list = ["Whitaker", "butterfly"]
my_list2 = ["Depp", "drums"]
new_list = my_list + my_list2


ANSWER = new_list
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.2 (1 points)
#
# Use the list [table, wall, desk, chair, floor].
#
# Add the words 'yellow' and 'money' as the second and third element.
#
# Answer with the modified list.
#
# Write your code below and put the answer into the variable ANSWER.
#

my_list1 = ["table", "wall", "desk", "chair", "floor"]
new_element = ['yellow','money']
my_list1[1:1] = ['yellow','money']


ANSWER = my_list1
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.2", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.3 (1 points)
#
# Use the list [table, wall, desk, chair, floor].
#
# Replace the third word with: 'potato'.
#
# Answer with the modified list.
#
# Write your code below and put the answer into the variable ANSWER.
#
my_list1 = ["table", "wall", "desk", "chair", "floor"]
my_list1[2] = 'potato'


ANSWER = my_list1
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.3", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.4 (1 points)
#
# Sort the list
#
# > [Dafoe, Sheen, Berenger, Depp, Whitaker]
#
# in descending alphabetical order. Answer with the sorted list.
#
# Write your code below and put the answer into the variable ANSWER.
#

word_list = ["Dafoe", "Sheen", "Berenger", "Depp", "Whitaker"]

word_list.sort()
word_list.reverse()

ANSWER = word_list
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.4", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.5 (1 points)
#
# Use `remove()` to delete the word:
#
# > 'cougar'
#
# from the list:
#
# > [lion, tiger, ozelot, bobcat, cougar]
#
# Answer with the modified list.
#
# Write your code below and put the answer into the variable ANSWER.
#

the_list = ["lion", "tiger", "ozelot", "bobcat", "cougar"]

the_list.remove("cougar")



ANSWER = the_list

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.5", ANSWER, False)

# --------------------------------------------------------------------------
# Section 2. Built-in list functions
#
# Some basic built-in functions.
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.1 (1 points)
#
# Use a built-in function to sum all numbers in the list:
#
# > [67, 50, 2, 39, 15]
#
# Answer with the result as an integer.
#
# Write your code below and put the answer into the variable ANSWER.
#

numbers = [67, 50, 2, 39, 15]
total = sum(numbers)

ANSWER = total
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.2 (1 points)
#
# Use built-in functions, such as `sum` and `len` to get the average value of
# the list:
#
# > [45, 22, 2, 498, 78]
#
# Answer with the result as a float with at most one decimal.
#
# Write your code below and put the answer into the variable ANSWER.
#

list_numbers = [45, 22, 2, 498, 78]
the_sum = sum(list_numbers)
result = the_sum/len(list_numbers)


ANSWER = round(result, 1)
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.2", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.3 (1 points)
#
# Use the built-in functions `split()` and `join()` to fix this string:
#
# > "The?grass?is?growing"
#
# into a real sentence, (without '?').
#
# Answer with the fixed string.
#
# Write your code below and put the answer into the variable ANSWER.
#

my_string = "The?grass?is?growing"
new_list2 = my_string.split('?')
fixed_string = ' '.join(new_list2)


ANSWER = fixed_string
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.3", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.4 (1 points)
#
# Use slice on the list
#
# > [tree, stone, grass, water, sky]
#
# and replace the second and third elements with the elements in the
# following list.
#
# > "green, purple"
#
# Answer with the modified list.
#
# Write your code below and put the answer into the variable ANSWER.
#

my_list4 = ["tree", "stone", "grass", "water", "sky"]

my_list4[1]= "green"
my_list4[2]= "purple"


ANSWER = my_list4
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.4", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.5 (1 points)
#
# Assign the list
#
# > [b, a, e, d, c]
#
# to a variable called 'list1'.
#
# Assign the list again, but to another variable called 'list2'.
#
# Answer with the result of 'list1 is list2'.
#
# Write your code below and put the answer into the variable ANSWER.
#

list1 = ['b', 'a', 'e', 'd', 'c']
list2 = ['b', 'a', 'e', 'd', 'c']

result = list1 is list2

ANSWER = result
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.5", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.6 (1 points)
#
# Use your lists from the last exercise. Assign 'list1' to another variable
# called 'list3' like this:
#
# > list3 = list1
#
# Answer with the result of 'list1 is list3'.
#
# Write your code below and put the answer into the variable ANSWER.
#

list3 = list1

result = list1 is list3


ANSWER = result

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.6", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.7 (1 points)
#
# Use your lists from the last exercise. Change the first element in 'list1'
# to
#
# > "s"
#
# Answer with 'list3'.
#
# Write your code below and put the answer into the variable ANSWER.
#

list1[0] = 's'


ANSWER = list3

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.7", ANSWER, False)

# --------------------------------------------------------------------------
# Section 3. Extra assignments
#
# These questions are worth 3 points each. Solve them for extra points.
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 3.1 (3 points)
#
# Create a function that returns the list passed as argument sorted in
# numerical and ascending order. Also multiply all values with 10.
#
# Use the list:
#
# > [567, 23, 12, 36, 7]
#
# and the built-in method `sort()`.
#
# Answer with the sorted list.
#
# Write your code below and put the answer into the variable ANSWER.
#

def sort_mylist(list31):
    """ returns the list as argument sorted in numerical and ascending order"""
    multiply = []
    for element in list31:
        multiply.extend([element * 10])
        multiply.sort()
    return multiply
my_list = [567, 23, 12, 36, 7]

ANSWER = sort_mylist(my_list)

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("3.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 3.2 (3 points)
#
# Create a function that takes the list:
#
# > [45, 22, 2, 498, 78]
#
# as argument.
#
# The function should multiply all even numbers by 1 and add 5 to all odd
# numbers.
#
# Answer with the modified list sorted in numerical order, descending.
#
# Write your code below and put the answer into the variable ANSWER.
#






ANSWER = "Replace this text with the variable holding the answer."

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("3.2", ANSWER, False)


dbwebb.exit_with_summary()
