from src.database.connection import SessionLocal
from src.database.models import Customer, Order
from datetime import datetime


def insert_sample_data():

    db = SessionLocal()

    try:
        # Create customer
        customer = Customer(
            name="Rahul Sharma",
            email="rahul@gmail.com"
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)

        # Create orders for this customer
        order1 = Order(
            product_name="Laptop",
            amount=65000,
            purchase_date=datetime(2026, 12, 10),
            status="Delivered",
            customer_id=customer.id
        )

        order2 = Order(
            product_name="Wireless Mouse",
            amount=1500,
            purchase_date=datetime(2026, 12, 15),
            status="Shipped",
            customer_id=customer.id
        )

        db.add_all([order1, order2])
        db.commit()

        print("Sample customer and orders inserted!")

    finally:
        db.close()


def get_order_details(customer_email: str):

    db = SessionLocal()

    try:
        # Find customer using email
        customer = (
            db.query(Customer)
            .filter(Customer.email == customer_email)
            .first()
        )

        if customer is None:
            return {"error": "Customer not found"}

        # Retrieve all orders belonging to customer
        orders = (
            db.query(Order)
            .filter(Order.customer_id == customer.id)
            .all()
        )

        # Convert database records into dictionaries
        order_details = []

        for order in orders:
            order_details.append({
                "order_id": order.id,
                "product": order.product_name,
                "amount": order.amount,
                "purchase_date": order.purchase_date.strftime("%Y-%m-%d"),
                "status": order.status
            })

        return {
            "customer_name": customer.name,
            "email": customer.email,
            "orders": order_details
        }

    finally:
        db.close()
