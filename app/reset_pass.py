from getpass import getpass

from app.database import SessionLocal
from app.models.model import User
from app.security.security import hash_password


db = SessionLocal()

try:
    email = input("Enter registered email: ")

    user = db.query(User).filter(User.email == email).first()

    if user is None:
        print("User not found!")
    else:
        new_password = getpass("Enter new password: ")
        confirm_password = getpass("Confirm new password: ")

        if len(new_password) < 8:
            print("Password must contain at least 8 characters.")

        elif new_password != confirm_password:
            print("Passwords do not match!")

        else:
            user.hashed_password = hash_password(new_password)

            db.commit()

            print("Password reset successfully!")

except Exception:
    db.rollback()
    raise

finally:
    db.close()