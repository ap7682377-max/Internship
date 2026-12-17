def calculate_salary():
    basic = 75000

    hra = basic * 20 / 100
    da = basic * 10 / 100

    gross = basic + hra + da

    if gross > 100000:
        bonus = gross * 5 / 100
    else:
        bonus = gross * 2 / 100

    final_salay = gross + bonus

    print("Basic Salary:", basic)
    print("Gross Salary:", gross)
    print("Bonus:", bonus)
    print("Final Salary:", final_salay)

calculate_salary()