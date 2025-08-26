
PASSWORD STRENGTH AND BREACH CHECKER

Password strength & breach checker is a python based tool that checks the strength of the password and verify whether it is compromised or not and for how manyy times.


🔐 Password Strength Checker

-> Uses regex (regular expression) module to test whether a password contains digits, uppercase letters, lowercase letters, and special characters.

-> How the code works?

    1) Takes the input password from user.
    2) Checks the password strength based on different rules.
        i)   Initialize the variable score with value 0.
        ii)  Length of the password:-
                If the length of the password is greater than or equal to 10 , then +1 score will be assigned.
                If same is less than 10, then the score 0 will be assigned.
        iii) Using regex module:-
                1) Check if the upper case alphabets in the password are in [A-Z]. If yes, then assign the score +1.
                2) Check if the lower case alphabets in the password are in [a-z]. if yes, then assign the score +1.
                3) Check if the numbers in the password are in  [0-9]. If yes, then assign the score +1.
                4) Check if the symbols in the password are in [!@#$%^&*()_\-+=<>?,./:;{}[\]\\]. If yes, assign the score +1.
    3) Check for the final strength as weak, moderate or strong.
        i)   If the total score (on addition) is 5, it means that the password is strong. All the rules of an ideal password are satisfied.
        ii)  If the total score is between 3 and 5, it means that 1 or 2 rules are uncovered.It's still okay. But the strength is moderate.
        iii) If the total score is less than 3, it means that only 2 rules are covered in the password. Your password is weak. Need to change it.

And this is how one can check for their password strength using Python.


 Password breach 
