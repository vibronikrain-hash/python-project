I = 1
for I in range(-1, 100,):
    print(I + 1)
print("Loop Over")
answer = input("Would you like the multiples of 7? Yes or No?")
if answer == ("Yes") or answer == ("yes"):
    L = 1
    for L in range(1, 11):
        print(L * 7)
else:
    if answer == ("No") or answer == ("no"):
        print("Okay")
list = input("Would you like to see my list? Yes or No?")
if list == ("Yes") or list == ("yes"):
    print("Hooray!")
    my_list = ["1. Lebron James", "2. Henry Cavil", "3. Liam Hemsworth", "4. Chris Hemsworth", "5. Johnny Stuart"]
    for item in my_list:
        print(item)
else:
    if list == ("No") or list == ("no"):
        print("Fine!")