#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OWL with a simple menu to start up with.
OWL doesnt do anything, just presents a menu with some choices.
You should add functinoality to OWL.
"""
def pick(bag, thing, position= None):
    """Accepts three arguments: bag, thing, and position."""
    if position is not None:
        try:
            position = int(position)
            if position >= len(bag):
                print(f"Error! Index {position} is out of range.")
                return bag
            bag.insert(position, thing)
            print(f"Added {thing} at position {position}.")
        except ValueError:
            print(f"Invalid index! Added {thing} to the end of the bag.")
            bag.extend([thing])
    else:
        bag.extend([thing])
        print(f"Added {thing} to the end of the bag.")
    return bag

def inventory(bag):
    """prints the number of items in the bag and all the items inside"""
    print(f"the bag contains {len(bag)} things")
    print(bag)

def drop(bag, things):
    """removes an item from the backpack"""
    if things in bag:
        bag.remove(things)
        print(f"removed {things} from the bag!")
    else:
        print(f"Error: {things} not found in the bag!")
    return bag

def swap(bag, arg1, arg2):
    """ Takes three arguments: the bag, and the items to swap places"""
    try:
        stuff1 = bag.index(arg1)
        stuff2 = bag.index(arg2)

        bag[stuff1], bag[stuff2] = bag[stuff2], bag[stuff1]
        print(f"changed {arg1} with {arg2}!")
    except ValueError:
        print(f"Error: the {arg1} or {arg2} not found in the bag")
    return bag
