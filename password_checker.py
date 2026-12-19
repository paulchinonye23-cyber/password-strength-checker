import getpass
print("===============================")
print("     PASSWORD STRENGTH CHECKER")
print("===============================")
password = getpass.getpass("Enter your password: ")
common_passwords = [
    "password",
    "password123",
    "12345678",
    "qwerty123",
    "admin123",
    "welcome123",
    "123456789",
    "iloveyou"
]
is_common = password.lower() in common_passwords
print("Is this a common password?", is_common)
print("Password length:", len(password))
has_uppercase = any(char.isupper() for char in password)
print("Contains uppercase letter:", has_uppercase)
has_lowercase = any(char.islower() for char in password)
print("Contains lowercase letter:", has_lowercase)
has_number = any(char.isdigit() for char in password)
print("Contains number:", has_number)
has_symbol = any(not char.isalnum() and not char.isspace() for char in password)
print("Contains special character:", has_symbol)
if is_common:
    strength = "Weak"
elif len(password) < 8:
    strength = "Weak"
elif len(password) >= 12 and has_uppercase and has_lowercase and has_number and has_symbol:
    strength = "Strong"
else:
    strength = "Medium"
print("Password Strength:", strength)
if is_common:
    print("Warning: This is a commonly used password.")
if not has_uppercase:
    print("Recommendation: Add at least one uppercase letter.")

if not has_lowercase:
    print("Recommendation: Add at least one lowercase letter.")

if not has_number:
    print("Recommendation: Include at least one number.")

if not has_symbol:
    print("Recommendation: Include at least one special character.")

if len(password) < 12:
    print("Recommendation: Use at least 12 characters.")
print("================================")
print("     Password Check Complete")
print("================================")
