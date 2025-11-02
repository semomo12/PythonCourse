
#!/usr/bin/env python3

"""
cb6cbe0b67da3929c6c1adea66fadfa9
python
lab2
v4
semh24
2024-09-09 18:14:25
v4.0.0 (2019-03-05)

Generated 2024-09-09 20:14:25 by dbwebb lab-utility v4.0.0 (2019-03-05).
https://github.com/dbwebb-se/lab
"""

from dbwebb import Dbwebb


# pylint: disable=invalid-name

dbwebb = Dbwebb()
dbwebb.ready_to_begin()



# ==========================================================================
# Lab 2 - python
#
# In this exercise we will look into flow-control. If-statements, for-loops
# and while-loops.
#



# --------------------------------------------------------------------------
# Section 1. Boolean operators and if-statements
#
# The basics of boolean operators and if-statements.
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.1 (1 points)
#
# Create three variables representing dice values: `dice1` = 5, `dice2` = 3
# and `dice3` = 1.
#
# Answer with the boolean value of the expression '`dice1` is greater than
# `dice2`'.
#
# Write your code below and put the answer into the variable ANSWER.
#

dice1 = 5
dice2 = 3
dice3 = 1




ANSWER = dice1 > dice2

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.2 (1 points)
#
# Sum the three variables `dice1`, `dice2` and `dice3`.
#
# Use an if-statement to decide if the sum of the three variables i greater
# than 11. If the sum is greater than 11 answer with 'big' otherwise answer
# with 'small'.
#
# Write your code below and put the answer into the variable ANSWER.


summa = dice1 + dice2 + dice3
if  summa > 11:
    resultatet = 'big'
else:
    resultatet = 'small'

ANSWER = resultatet


# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.2", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.3 (1 points)
#
# Add the sum of `dice4` = 1 and `dice5` = 5 to the sum of the three other
# dices.
#
# Use an if, elseif, else statement to check the total value of the dices.
# Answer with 'small' if the sum is smaller than 11, 'intermediate' if the
# sum is greater than or equal to 11 but smaller than 21. If the sum is
# greater than or equal to 21 answer with 'big'.
#
# Write your code below and put the answer into the variable ANSWER.

dice4 = 1
dice5 = 5
result = ""
summa_13 = dice1 + dice2 + dice3 + dice4 + dice5
if  summa_13 < 11:
    result = 'small'
elif 21 > summa_13 >= 11:
    result = "intermediate"
elif summa_13 >= 21:
    result = 'big'

ANSWER = result

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.3", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.4 (1 points)
#
# Create a variable `summer_wword` containing the wword 'water'.
# Answer with True if `summer_wword` contains the letter 's' otherwise answer
# with False.
#
# Tip: Use the `in` operator.
#
# Write your code below and put the answer into the variable ANSWER.

summer_wword = 'water'
answer = 's' in summer_wword



ANSWER = answer

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.4", ANSWER, False)

# --------------------------------------------------------------------------
# Section 2. For-loops
#
# The basics of iteration and for-loops.
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.1 (1 points)
#
# Loop through the numbers 0 to 10 (10 included) and concatenate a string
# with the numbers comma-separated. You should have a comma at the end of the
# string.
#
# Answer with the string.
#
# Write your code below and put the answer into the variable ANSWER.

result21 = ""
for number in range(11):
    result21 = f"{result21}{number},"




ANSWER = result21

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.2 (1 points)
#
# Loop through the letters of the variable `summer_wword` from above.
# Concatenate the consonants from `summer_wword` and answer with the new wword.
#
# Tip: Create a string that contains consonants and check if each letter is
# in it.
#
# Write your code below and put the answer into the variable ANSWER.
#

summer_wword = 'water'
konsonanter = 'bcdfghjklmnpqrstvwxz'
answer22 = ''
for letter in summer_wword:
    if letter in konsonanter:
        answer22 += letter




ANSWER = answer22


# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.2", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 2.3 (1 points)
#
# Loop through all numbers from 30 to 83 both numbers included. Add all odd
# (udda) numbers together and answer with the result.
#
# Tip: Use the modulus % operator.
#
# Write your code below and put the answer into the variable ANSWER.
#



summa23 = 0
for nummer in range(30, 84):
    if nummer % 2 != 0:
        summa23 += nummer




ANSWER = summa23

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("2.3", ANSWER, False)

# --------------------------------------------------------------------------
# Section 3. While-loops
#
# The basics of while-loops.
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 3.1 (1 points)
#
# Create a while-loop that starts at value 4 and ends when the value is
# greater than 25, the value should be incremented by 3 for each iteration.
# Concatenate a string with the values comma-separated. You should have a
# comma at the end of the string.
#
# Answer with the string.
#
# Write your code below and put the answer into the variable ANSWER.
#

value = 4
result31 = ""
while value <= 25:
    result31 += str(value) + ","
    value += 3



ANSWER = result31

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("3.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 3.2 (1 points)
#
# Create a while-loop that subtracts 4 from 48, 74 times. Answer with the
# result.
#
# Write your code below and put the answer into the variable ANSWER.
#


tal = 48
count = 0

while count < 74:
    tal -= 4
    count += 1

ANSWER = tal


# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("3.2", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 3.3 (1 points)
#
# Create a while-loop that calculates the factorial number for 7, 7!. The
# factorial of a number is the number multiplied by all smaller integers
# greater than 1. The factorial of 7 is `7 * 6 * 5 * 4 * 3 * 2 * 1`. Answer
# with the result.
#
# Write your code below and put the answer into the variable ANSWER.
#


number = 7
factorial = 1

while number > 1:
    factorial *= number
    #factorial = factorial * number
    number -= 1



ANSWER = factorial

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("3.3", ANSWER, False)

# --------------------------------------------------------------------------
# Section 4. Extra assignments
#
# These questions are worth 3 points each. Solve them for extra points.
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 4.1 (3 points)
#
# Use a for-loop or a while-loop to reverse the wword 'disproportionality'.
#
# Answer with the reversed wword.
#
# Write your code below and put the answer into the variable ANSWER.
#


word = "disproportionality"
omvand = ""

for char in word:
    omvand = char + omvand





ANSWER = omvand

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("4.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 4.2 (3 points)
#
# Swedish numberplates consist of three letters and three numbers (Not using
# new plates which can have more letters). The numbers range from 001 to 999.
# Using one of the four common rules of arithmetics (+, -, *, /), on how many
# of the numberplates can the two first numbers give the third number? We
# only care about the numbers, we ignore letters for this assignment.
#
# Do not count multiple times if more than one rule of arithmetics work.
#
# Examples:
# '123' can be combined to 1 + 2 = 3. So this numberplate is good. Since this
# matched on + operator, we don't continue checking with the other operators.
# '129' 1 and 2 cannot be combined to give 9 using the four rules of
# arithmetics, so this does not work.
#
#
# Answer with the number of numberplates.
#
# Write your code below and put the answer into the variable ANSWER.
#

#0+0
#0-0
#0*0
#0/0
#001

count42 = 0
for i in range(1, 1000):
    num_str = f"{i:03}"

    a = int(num_str[0])
    b = int(num_str[1])
    c = int(num_str[2])

    if a + b == c:
        count42 += 1
    elif a - b == c:
        count42 += 1
    elif a * b == c:
        count42 += 1
    elif b != 0  and  a / b == c:
        count42 += 1





ANSWER = count42
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("4.2", ANSWER, False)


dbwebb.exit_with_summary()
