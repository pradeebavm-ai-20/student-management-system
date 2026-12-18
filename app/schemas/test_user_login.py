from app.schemas.user_schema import UserLogin

# Valid login data
login = UserLogin(
    email="pradeeba@gmail.com",
    password="SecurePass123"
)

print("Valid login data accepted!")

# Invalid email test
try:
    UserLogin(
        email="invalid-email",
        password="SecurePass123"
    )
except Exception as e:
    print("\nInvalid email rejected:")
    print(e)

# Short password test
try:
    UserLogin(
        email="pradeeba@gmail.com",
        password="123"
    )
except Exception as e:
    print("\nShort password rejected:")
    print(e)