import jwt

from app.security.security import (
    create_access_token,
    SECRET_KEY,
    ALGORITHM
)

# Create a JWT token
token = create_access_token(
    data={"sub": "1"}
)

print("JWT Token Generated Successfully!")
print(token)

# Decode the token to verify its contents
decoded_token = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM]
)

print("\nDecoded Token:")
print(decoded_token)
