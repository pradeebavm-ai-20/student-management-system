'''from app.database import engine, Base
#from app import models
from app.models.model import Student

Base.metadata.create_all(bind=engine)

print("Student table created successfully!")'''

from app.database import engine, Base
from app.models.model import Student, User

# Create all registered database tables
Base.metadata.create_all(bind=engine)

print("Student and User tables created successfully!")