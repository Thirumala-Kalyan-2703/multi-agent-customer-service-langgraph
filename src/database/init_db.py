from src.database.connection import engine, Base
from src.database.models import Customer, Order

Base.metadata.create_all(bind=engine)

print("Customer and Order tables created successfully!")