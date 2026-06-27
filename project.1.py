# AGE CALCULATOR

def calculate_age(birth_year, current_year):
    age = current_year - birth_year
    return age
current_year = 2026

user = int(input("Enter your birth year: "))
print("Your age is:", calculate_age(user, current_year))
