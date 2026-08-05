def add_fruit(inventory, fruit, quantity):

    if fruit in inventory:
        inventory[fruit] += quantity
    else:
        inventory[fruit] = quantity

new_inventory = {}
add_fruit(new_inventory, 'strawberrries', 10)
if ('strawberries' in new_inventory):
    print("pass")
else:
    print("fail")

add_fruit(new_inventory, 'strawberries', 25)
if(new_inventory['strawberries']==35):
    print("pass")
else:
    print("fail")

def gcd(m, n):
    while m % n != 0:
        oldm = m
        oldn = n

        m = oldn
        n = oldm % oldn

    return n

