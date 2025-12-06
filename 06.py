
#Write a function
def is_leap(year):
    # Step 1: must be divisible by 4
    if year % 4 != 0:
        return False
    
    # Step 2: centuries require an extra check
    if year % 100 == 0:
        return year % 400 == 0

    # All other cases that passed step 1 are leap years
    return True


year = int(input())
print(is_leap(year))