"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 1
SUPERLIST = 2
EQUAL = 3
UNEQUAL = 4


def sublist(list_one, list_two): 
    list_one_tot = len(list_one)
    list_two_tot = len(list_two)
    is_sublist = True
    is_superlist = True
    
    if list_one == list_two:
        return EQUAL
    else:
        if list_one_tot == 0 and list_two_tot > 0:
            return SUBLIST
        
        if list_two_tot == 0 and list_one_tot > 0:
            return SUPERLIST

        if list_one_tot < list_two_tot:
            if evaluate_list(list_two, list_one):
                return SUBLIST
                
        else:
            if evaluate_list(list_one, list_two):
                return SUPERLIST

    return UNEQUAL

def evaluate_list(large_list, small_list):
    list_compare = []
    lg_list_count, sm_list_count = len(large_list), len(small_list)
    lg_count = 0

    while lg_count < lg_list_count:
        lg_item = large_list[lg_count]
        compare_count = len(list_compare)
        
        if compare_count == sm_list_count:
            break

        if compare_count < sm_list_count:
            if lg_item == small_list[compare_count]:
                list_compare.append(lg_item)
            else:
                if compare_count > 0:
                    list_compare.clear()
                    lg_count -= compare_count

        lg_count += 1
    
    if small_list != list_compare:
        return False

    return True

    

        
    
