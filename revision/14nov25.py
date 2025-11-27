# name= "MuhammadAhad"
# print(name[0:5])
# print(name.upper())
# print(name.count("a"))
# print(name.lower())
# print(name.split(","))
# print(name.strip())

# name = "Muhammad Ahad "
# print("split method",name.split(','))
# new_string = " ".join(name.split())
# print(new_string)
# replace_string = new_string.replace("Ahad", "Ahmad")
# print(replace_string)
def my_function():
    a = input("Enter a number: ")
    print(type(a))

    if isinstance(a, str):
        print("Return Type Must be int")
    else:
        return 0
a=my_function()
print(a)