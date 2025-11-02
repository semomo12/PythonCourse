#!/usr/bin/env python3

"""
08c30b355d4a4a5b370775bf050e2f74
python
lab6
v4
semh24
2024-11-10 16:48:47
v4.0.0 (2019-03-05)

Generated 2024-11-10 17:48:47 by dbwebb lab-utility v4.0.0 (2019-03-05).
https://github.com/dbwebb-se/lab
"""

from dbwebb import Dbwebb


# pylint: disable=invalid-name

dbwebb = Dbwebb()
dbwebb.ready_to_begin()



# ==========================================================================
# Lab 6 - python
#
# During these exercises we train on reading, writing and appending data to
# text file's.
#



# --------------------------------------------------------------------------
# Section 1. Files
#
#
#



# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.1 (1 points)
#
# Read the `quotes.txt` -file in UTF-8 encoding and store the content into a
# variable. Answer with the number of characters in the file.
#
# Write your code below and put the answer into the variable ANSWER.
#

filhandler = open ('quotes.txt', "r", encoding="UTF-8" )
content =  filhandler.read()
filhandler.close()
ANSWER = len(content)
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.1", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.2 (1 points)
#
# Use your variable from the exercise above and answer with the contents on
# line number 2. You should not have a newline at the end of the line.
#
# Write your code below and put the answer into the variable ANSWER.
#

filhandler = open ('quotes.txt', "r", encoding="UTF-8" )
line1=filhandler.readline()
line2=filhandler.readline()


filhandler.close()

ANSWER =line2.strip()
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.2", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.3 (1 points)
#
# First, read the content inside of quotes.txt and remove the 5 last rows.
# Then replace line number 6 with the new string "I am replaced".
# Then, create a new file called `newQuotes.txt` where you save the new
# changes. Replace `newQuotes.txt` if it already exists.
#
# Answer with the new content inside `newQuotes.txt`. Don't have a "\n" on
# the last line.
#
# Write your code below and put the answer into the variable ANSWER.
#

with open ('quotes.txt', "r", encoding="UTF-8" ) as f:
    content = f.readlines()
    content = content[:-5]
    content[5] =  "I am replaced\n"

with open('newQuotes.txt', "w", encoding="UTF-8" ) as newfile:
    newfile.write("".join(content))

with open('newQuotes.txt', "r", encoding="UTF-8" ) as f:
    new_content = f.read().rstrip()

ANSWER=new_content#[:-1]
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.3", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.4 (1 points)
#
# Append the following sentence on a new line at the end of newQuotes.txt and
# answer with the content.
#
# *"The important thing is not to stop questioning."*
#
# Write your code below and put the answer into the variable ANSWER.
#

with open('newQuotes.txt', "a", encoding="UTF-8" ) as f:
    f.write("The important thing is not to stop questioning.")

with open('newQuotes.txt', "r", encoding="UTF-8" ) as f:
    ANSWER = f.read().rstrip()

# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.4", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.5 (1 points)
#
# Store the number of empty lines that `passwords.txt` has and create a new
# file called `newPasswords.txt` containing the lines that are not empty.
#
# Answer with the following:
#
# *passwords.txt has X empty lines and contains: Y*
#
# Replace `X` with the number of empty lines and `Y` with the new files
# content.
#
# Write your code below and put the answer into the variable ANSWER.
#
X=0
Y=[]
with open('passwords.txt', "r", encoding="UTF-8" ) as f:
    content=f.readlines()
    for line in content:
        if line.strip() == "":
            X +=1
        else: Y.append(line)

with open('newPasswords.txt', "w", encoding="UTF-8" ) as newf:
    newf.write("".join(Y))
    answer = "".join(Y)

ANSWER = f"passwords.txt has {str(X)} empty lines and contains: {answer}"
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.5", ANSWER, False)

# """"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# Exercise 1.6 (3 points)
#
# Write the content of line numbers 2, 3 and 4 from `quotes.txt` to a new
# file that you create called `extraQuotes.txt`. Replace `extraQuotes.txt` if
# it already exists.
# Save the total number of characters and the 9 first characters of the
# second line into variables.
#
# Answer with the following string:
# "The file has X characters and the 9 first of the second row are: Y"
#
# **Example**:
# *"The file has 220 characters and the 9 first of the second row are: - Jon
# Doe"*
#
# Do not include newlines when you count the number of characters.
#
# Write your code below and put the answer into the variable ANSWER.
#

with open ('quotes.txt', "r", encoding="UTF-8" ) as f:
    content = f.readlines()
lines= content[1:4]

with open ('extraQuotes.txt', "w", encoding="UTF-8" ) as f:
    f.writelines(lines)
    X=0
    for line in lines:
        X += len(line.strip('\n'))
    Y = lines[1].strip('\n')

ANSWER = f"The file has {X} characters and the 9 first of the second row are: {Y[0:9]}"
# I will now test your answer - change false to true to get a hint.
dbwebb.assert_equal("1.6", ANSWER, False)


dbwebb.exit_with_summary()
