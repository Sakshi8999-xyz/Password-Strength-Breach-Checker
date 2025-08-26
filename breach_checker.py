
# Have I been pwned?......Is my password compromised?...... Let's check out...

import hashlib           # converts password into fixed-length string 
import requests          # make HTTP requests to websites/APIs


def breach_checker(password):


# Convert the input password into hash (sha1 used here)

    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()  


# Splitting sha1 hash into parts   
    
    head = sha1_hash[:5]
    tail = sha1_hash[5:]


# API url using the head and request to be sent

    url= f"https://api.pwnedpasswords.com/range/{head}"
    response= requests.get(url)


# Checks if API returns a successful response

    if response.status_code != 200:
        raise RuntimeError(f"Error fetching data: {response.status_code}")


# check for tail match now
    
    for line in response.text.splitlines():
        t , count = line.split(":")
        if t == tail:
            return f"Password has been found {count} times in the breach. You need to change it."
    return f"Pasword not found in breaches."
        

# input/output

password= input("Enter your password: ")
output= breach_checker(password)
print(output)

