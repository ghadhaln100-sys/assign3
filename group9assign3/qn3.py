def student_info(name, age=18, *args, **kwargs):
    print("Name:", name)
    print("Age:", age)

    if args:
        print("Additional Positional Info:", args)

    if kwargs:
        print("Additional Keyword Info:", kwargs)

print("Positional Arguments")
student_info("Vera", 21)

print("\nKeyword Arguments")
student_info(name="Ghadal", age=22)

print("\nDefault Arguments")
student_info("Karim")

print("\n*args and **kwargs")
student_info("Georgie", 20, "Data Science", "Year 3", hobby="Coding", grade="A")
