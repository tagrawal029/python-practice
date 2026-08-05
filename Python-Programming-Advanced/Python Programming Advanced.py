eng2sp = {}
eng2sp['one'] = 'uno'
eng2sp['two'] = 'dos'
eng2sp['three'] = 'tres'
eng2sp['four'] = 'quatro'
print(eng2sp)
value = eng2sp['two']
print(value)
#del is when you want to delete one part of the list - del is delete
del eng2sp['two']
print(eng2sp)
#there are many dictionary methods

for i in eng2sp():
    print("Got the key as",k, "which maps to the value of", inventory[k])
keylist = list(inventory.keys())
print(keylist)

#in and not in operators can test if a key is in the dictionary:
inventory = {'apples': 430, 'bananas': 312, 'oranges': 525, 'pears': 217}
print('apples' in inventory)

if 'bananas' in inventory:
    print(inventory['bananas'])
else:
            print("i don't have bananas")
#get method allows us to access the value associated with a key, similar to the operator. The important difference is that get will not cause a runtime error if the key is not present
keylist = list(inventory.keys())

keylist.sort()
print(keylist[3])
    

