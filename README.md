
PASSWORD STRENGTH AND BREACH CHECKER

Password strength & breach checker is a python based tool that checks the strength of the password and verify whether it is compromised or not and for how many times.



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


 🔐 Password Breach Checker

-> Uses hashlib and requests modules.
        i) Hashlib is used to create a Sha-1 hash of the password.
        ii) Requests is used to make an HTTP request to the Have I Been pwned API.

-> 'Have I Been pwned API' is used for the hash searches and check if the passwords are compromised or not and for how many times.

-> How the code works?

        1) Takes the input password from user.
        2) Using "hashlib", "hashlib.sha1(password.encode("utf-8")).hexdigest().upper()" converts the password into a SHA1 hash.
        3) Generated hash must be split into two parts, namely, head and tail, where head stores the first 5 characters of the hash while tail
           stores the remaining characters of the hash.
           This is called k-anonymity where only first 5 characters are sent to the API and not the whole hash, so that the hash remains private.
        4) "https://api.pwnedpasswords.com/range/{head}" is the API url that searches for the characters stored in head and returns all the leaked 
           passwords with first five characters same as head.
        5) "response.status_code != 200:
            raise RuntimeError(f"Error fetching data: {response.status_code}")" ensures that the program only continues if the API works properly.
            Otherwise, it raises an error immediately with the status code for debugging.
        6) The final loop checks each leaked password suffix from the API.
           If  hash suffix (tail) is there password is leaked and return the times it has been found.
           If not, then it is safe.

And this is how , one can know the strength of their password in terms of whether the password is in breach or not.


                
