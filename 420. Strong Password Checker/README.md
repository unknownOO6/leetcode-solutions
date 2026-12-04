# 420. Strong Password Checker

### Difficulty: Hard

## Description
A password is considered strong if the below conditions are all met:


	It has at least 6 characters and at most 20 characters.
	It contains at least one lowercase letter, at least one uppercase letter, and at least one digit.
	It does not contain three repeating characters in a row (i.e., "Baaabb0" is weak, but "Baaba0" is strong).


Given a string password, return the minimum number of steps required to make password strong. if password is already strong, return 0.

In one step, you can:


	Insert one character to password,
	Delete one character from password, or
	Replace one character of password with another character.


 
Example 1:
Input: password = "a"
Output: 5
Example 2:
Input: password = "aA1"
Output: 3
Example 3:
Input: password = "1337C0d3"
Output: 0

 
Constraints:


	1 <= password.length <= 50
	password consists of letters, digits, dot '.' or exclamation mark '!'.

## Submission Details
- **Status**: Accepted
- **Runtime**: 0 ms
- **Memory**: 19272000
- **Language**: python3

## Code
```python3
class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        missing = 3
        if any(c.islower() for c in password):
            missing -= 1
        if any(c.isupper() for c in password):
            missing -= 1
        if any(c.isdigit() for c in password):
            missing -= 1

        replace = 0
        one = two = 0

        i = 2
        while i < n:
            if password[i] == password[i - 1] == password[i - 2]:
                length = 2
                while i < n and password[i] == password[i - 1]:
                    length += 1
                    i += 1

                replace += length // 3

                if length % 3 == 0:
                    one += 1
                elif length % 3 == 1:
                    two += 1
            else:
                i += 1

        if n < 6:
            return max(missing, 6 - n)

        if n <= 20:
            return max(missing, replace)

        delete = n - 20

        replace -= min(delete, one)
        delete -= min(delete, one)

        use = min(delete, two * 2)
        replace -= use // 2
        delete -= use

        use = delete // 3
        replace -= use

        return (n - 20) + max(missing, replace)
```
