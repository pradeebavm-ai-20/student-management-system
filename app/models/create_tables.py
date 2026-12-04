from app.database import engine, Base
#from app import models
from app.models.model import Student

Base.metadata.create_all(bind=engine)

print("Student table created successfully!")