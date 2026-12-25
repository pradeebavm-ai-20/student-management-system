from types import SimpleNamespace
from fastapi import HTTPException
import app.security.permission 

# Admin user
admin = SimpleNamespace(role="admin")

# Student user
student = SimpleNamespace(role="student")

# Test admin access
result = app.security.permission.require_role(admin, ["admin"])
print("Admin access granted:", result.role)

# Test student access
try:
    app.security.permission.require_role(student, ["admin"])
except HTTPException as e:
    print("Student access denied:", e.status_code)
    print("Message:", e.detail)