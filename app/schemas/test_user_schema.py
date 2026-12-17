from app.schemas.user_schema import UserCreate

# Test valid user data
user = UserCreate(
    name="Pradeeba",
    email="pradeeba@gmail.com",
    password="SecurePass123"
)

print("Valid user data:")
print(user)

# Test invalid email
try:
    invalid_user = UserCreate(
        name="Pradeeba",
        email="invalid-email",
        password="SecurePass123"
    )
except Exception as e:
    print("\nInvalid email rejected:")
    print(e)

# Test short password
try:
    invalid_password = UserCreate(
        name="Pradeeba",
        email="test@gmail.com",
        password="123"
    )
except Exception as e:
    print("\nShort password rejected:")
    print(e)