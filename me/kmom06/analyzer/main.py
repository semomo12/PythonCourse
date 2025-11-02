#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
analyze text and words
"""
import analyzer
def main():
    """main function"""
    defaultfile = "phil.txt"

    stop = False
    while not stop:
        print(chr(27) + "[2J" + chr(27) + "[;H")
        print("Analyzer")
        print("lines) Count lines")
        print("words) Count words")
        print("letters) Count letters")
        print("word_frequency) Find 7 most used words")
        print("letter_frequency) Find 7 most used letters")
        print("all) Do everything")
        print("change) Change file")
        print("q) Quit.")

        choice = input("--> ")

        if choice == "q":
            print("Bye, and welcome back anytime!")
            stop = True

        elif choice == "lines":
            lines = analyzer.analyze_lines(defaultfile)
            print(f"Number of lines: {lines}")
        elif choice == "words":
            words = analyzer.analyze_words(defaultfile)
            print(f"number of words: {words}")
        elif choice == "letters":
            letters = analyzer.analyze_letters(defaultfile)
            print(f"number of letters: {letters}")
        elif choice == "word_frequency":
            word_frequency = analyzer.analyze_word_frequency(defaultfile)
            print (f"7 most used words: {word_frequency}")
        elif choice == "letter_frequency":
            letter_frequency = analyzer.analyze_letter_frequency(defaultfile)
            print (f"7 most used letters: {letter_frequency}")
        elif choice == "all":
            all_results = analyzer.analyze_all(defaultfile)
            print(all_results)
        elif choice == "change":
            file_to_change = input("Enter the name of the file you want to analyze: ")
            defaultfile = analyzer.change_file(file_to_change)

        else:
            print("That is not a valid command. You can only choose from the menu.")

        if not stop:
            input("\nPress enter to continue...")

if __name__ == "__main__":
    main()
