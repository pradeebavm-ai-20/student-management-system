from app.schemas.schema import StudentCreate, StudentUpdate, StudentResponse

# Test 1: Check imports
print("1. All schemas imported successfully!")

# Test 2: Check StudentCreate
student = StudentCreate(
    name="Pradeeba",
    email="pradeeba@gmail.com",
    department="AI&DS",
    age=19
)

print("\n2. StudentCreate validation successful!")
print(student)

# Test 3: Check StudentUpdate
updated_student = StudentUpdate(
    name="Pradeeba VM",
    email="pradeeba@gmail.com",
    department="AI&DS",
    age=19
)

print("\n3. StudentUpdate validation successful!")
print(updated_student)

# Test 4: Check StudentResponse
response = StudentResponse(
    id=1,
    name="Pradeeba",
    email="pradeeba@gmail.com",
    department="AI&DS",
    age=19
)

print("\n4. StudentResponse validation successful!")
print(response)

print("\nAll schema tests passed!")