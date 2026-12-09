def convert_to_kgs(lbs):
    kgs = round((lbs * 0.453592), 2)
    message = ""
    if lbs == 1:
        message = f"{lbs} pound equals {kgs:.2f} kilograms."
    elif kgs == 1:
        message = f"{lbs} pounds equals {kgs:.2f} kilogram."
    else:
        message = f"{lbs} pounds equals {kgs:.2f} kilograms."
    return message

print(convert_to_kgs(2.20462))
print(convert_to_kgs(1))
print(convert_to_kgs(0))
print(convert_to_kgs(100))
print(convert_to_kgs(2.5))
