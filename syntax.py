# ============================
# TODO:Question 1
# ============================
def pseudo_range(n):
    """Question 1 - pseudo_range(n)

Convert the following pseudocode into Python inside the pseudo_range(n) function:

FOR i FROM 1 TO n INCLUSIVE DO
PRINT i
END FOR
"""
    for i in range(1, n + 1):
       print(i)

# ============================
# TODO:Question 2
# ============================

def do_not_panic(n) -> bool:
    """
    Question 2 - do_not_panic(n)

This function must:


Compute the sum of numbers from 1 to n


Return True if the sum is even


Return False if the sum is odd


The provided code contains syntax errors and logical errors.
Fix the loop, the arithmetic, and the return condition.

            (3, True), # 1+2+3 = 6
            (4, True), # 1+2+3+4 = 10
            (5, False), # 1+2+3+4+5 = 15 
            (6, False), # 1+2+3+4+5+6 = 21
            (7, True), # 1+2+3+4+5+6+7 = 28
            (8, True), # 1+2+3+4+5+6+7+8 = 36
            (10, False), # 1+2+3+4+5+6+7+8+9+10 = 45
    """
    ls = []
    for i in range(1, n + 1):
        ls.append(i)
    if sum(ls) % 2 == 0:
        return True
        
    else:
        if sum(ls) % 2 != 0:
            return False

# ============================
# TODO: Question 3
# ============================

def countdown_even(n: int) -> None:
    """Question 3 - countdown_even(n)

Fix the function so that it:


Uses a loop


Prints all even numbers from n down to 0 (inclusive)


Prints each number on its own line


Correctly decreases the value of n each iteration


The starter version contains broken logic and broken operators — repair it properly.

"""

    while n >= 0:
        if n % 2 == 0:
            print(n)
        n -= 1





# ============================
# TODO: Question 4
# ============================

def check_password(password: str) -> str:
    """Question 4 - check_password(pass)

Write a function check_password(password: str) -> str that returns a password strength rating based on the rules below:

Condition
Required Return Value

Password is empty
"Invalid"

Password length is less than 6 characters
"Weak"

Contains letters and numbers
"Medium"

Contains letters, numbers, and symbols (!@#$%^&*)
"Strong"

You must complete the missing conditions and correctly implement:

has_letter
has_number
has_symbol
"""
    if len(password) == 0:
            return "Invalid"
    
    if len(password) < 6:
            return "Weak"
                
    num = False
    upper = False
    lower = False
    has_symbol = False

    if len(password) >= 6:
        for s in password:
            if s.isdigit():
                num = True 
            if s.islower():
                lower = True
            if s.isupper():
                upper = True
            if s in "!@#$%^&*":
                has_symbol = True

        if has_symbol:
            return "Strong"
        else:
            return "Medium"
        
print(check_password("Ntsako123!"))

# ============================
# TODO: Question 5
# ============================

def reverse_words(sentence: str) -> str:
    """Question 5 - reverse_words(sentence)

Complete the function so that it:

Reverses the order of words (NOT the letters)


Input:  "This is  a test"
Output: "test a is This"""

    sentence = sentence.split()
    sent1 = sentence[::-1]
    sent = " ".join(sent1)
    return sent
