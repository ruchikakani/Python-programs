

from datetime import datetime

name=input("Enter your name:")
age=int(input("Enter your age:"))

current_year=datetime.now().year
birth_year=current_year-age

print(f"Hello {name} !your birth year is {birth_year}")