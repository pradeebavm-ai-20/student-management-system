from app.security.security import hash_password,verify_password

#Registration

password = "SecurePass123"

hashed_password = hash_password(password)

print("Original password:", password)
print("Hashed password:", hashed_password)

print("Password hashed successfully!")

# Login with correct password
result1 = verify_password("SecurePass123", hashed_password)

print("Correct password:", result1)

# Login with incorrect password
result2 = verify_password("WrongPassword123", hashed_password)

print("Incorrect password:", result2)