print("================================")
print("     PASSWORD STRENGTH CHECKER")
print("================================")

password = input("Enter a test password: ")

# Check password length
length = len(password)

# Check uppercase letters
has_upper = any(char.isupper() for char in password)

# Check lowercase letters
has_lower = any(char.islower() for char in password)

# Check numbers
has_digit = any(char.isdigit() for char in password)

# Check special characters
has_special = any(not char.isalnum() for char in password)

# Display results
print("\nPassword Analysis")
print("-------------------------")

print(f"Length: {length}")
print(f"Uppercase: {has_upper}")
print(f"Lowercase: {has_lower}")
print(f"Numbers: {has_digit}")
print(f"Special characters: {has_special}")


score = 0
if length >= 12:
    score +=1 
if has_upper:
    score +=1
if has_lower:
    score +=1
if has_digit:
    score +=1
if has_special:
    score +=1
elif length <=12:
     print("Password should contain at least 12 characters.")


print ("password Strength")

if score <=2:
    print(" Weak password")

elif score <=4:
    print("Moderate password")



else:
    print("Strong password")

    print(f"Score: {score}/5")
