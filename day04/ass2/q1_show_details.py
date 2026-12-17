def show_details(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city.upper)

    if age < 18:
        print("Category: Minor")
    elif age >= 18 and age <= 59:
        print("Category: Adult")
    else:
        print("Category: Senoir Citizen")

show_details("Kalpesh", 20, "Ichalkaranji")
        