from app.security.security import (
    create_access_token,
    verify_access_token
)

# Generate token
token = create_access_token(
    data={"sub": "1"}
)

print("Token generated successfully!")

# Verify token
payload = verify_access_token(token)

if payload:
    print("Token verification successful!")
    print("User ID:", payload["sub"])
else:
    print("Invalid token!")