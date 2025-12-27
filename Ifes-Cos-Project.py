def compute_tax(income, brackets):
    tax = 0
    previous_limit = 0

    for upper, rate in brackets:
        if income > upper:
            tax += (upper - previous_limit) * rate
            previous_limit = upper
        else:
            tax += (income - previous_limit) * rate
            break

    return tax


# 2009 tax brackets (upper limit, tax rate)
single = [
    (8350, 0.10),
    (33950, 0.15),
    (82250, 0.25),
    (171550, 0.28),
    (372950, 0.33),
    (10**12, 0.35)
]

married_joint = [
    (16700, 0.10),
    (67900, 0.15),
    (137050, 0.25),
    (208850, 0.28),
    (372950, 0.33),
    (10**12, 0.35)
]

married_separate = [
    (8350, 0.10),
    (33950, 0.15),
    (68525, 0.25),
    (104425, 0.28),
    (186475, 0.33),
    (10**12, 0.35)
]

head_household = [
    (11950, 0.10),
    (45500, 0.15),
    (117450, 0.25),
    (190200, 0.28),
    (372950, 0.33),
    (10**12, 0.35)
]

# Put all bracket sets in one list for easy picking
brackets_list = [single, married_joint, married_separate, head_household]


# ===== Program Starts Here =====
status = int(input("Enter filing status (0=single, 1=married jointly, 2=married separately, 3=head of household): "))
income = float(input("Enter taxable income: "))

tax = compute_tax(income, brackets_list[status])

print(f"Your tax is: ${tax:,.2f}")
