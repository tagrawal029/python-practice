def simple_merge(dict1, dict2):
    """ Merges two dictionaries based on the largest value in a given mapping."""

    merged = dict1
    for key in dict2:
        if key not in merged or dict2[key] > merged[key]: #Enable it to conditionally replace if the key already exists
            merged[key] = dict2[key]
    return merged

dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
merged_dict = simple_merge(dict1, dict2)
print(merged_dict)



def add_fruit(inventory, fruit, quantity):
     # write the body of this function

    if fruit in inventory:
        inventory[fruit] +=quantity
    else:
        inventory[fruit] = quantity

# make these tests work...
new_inventory = {}
add_fruit(new_inventory, 'strawberries', 10)
#  Add code test that 'strawberries' in new_inventory

if('strawberries' in new_inventory):
    print("pass")
else:
    print("fail")

add_fruit(new_inventory, 'strawberries', 25)
#  Add code to test that new_inventory['strawberries'] is now 35)
if(new_inventory['strawberries'] == 35):
    print("pass")
else:
    print("fail")

