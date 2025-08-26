
import re    #search patterns in text



def strength_checker(password):

    score = 0             #Initial value of score


# Give score according to length

    if len(password) < 10:
        score += 0
    if len(password) >= 10:
        score += 1

    
# Give score according to pattern match

    if re.findall(r"[0-9]", password):
        score += 1

    if re.findall(r"[A-Z]", password):
        score += 1

    if re.findall(r"[a-z]", password):
        score += 1

    if re.findall(r"[!@#$%^&*()_\-+=<>?,./:;{}[\]\\]", password):
        score += 1

    
# Check final strength

    if score >= 5:
        return f"Password is strong. Your score out of 5 is {score}"

    if score >=3 and score < 5:
        return f"Password is moderate. Your score out of 5 is {score}"

    if score < 3:
        return f"Password is weak. Yor score out of 5 is {score}"

    
# Input/Output

password = input("Enter your password: ")
output = strength_checker(password)
print(output)






