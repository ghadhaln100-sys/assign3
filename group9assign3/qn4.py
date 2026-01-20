def change_number(x):
    x = 100

def change_list(lst):
    lst[0] = 999

num = 10
print("Before change_number:", num)
change_number(num)
print("After change_number:", num)

my_list = [100, 200, 300]
print("\nBefore change_list:", my_list)
change_list(my_list)
print("After change_list:", my_list)

#Integers = behave like call by value thus, original doesn’t change.
#lists = behave like call by reference thus, original can be modified.
