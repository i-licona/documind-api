from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.customer import Customer


class CustomerRepository:

    @staticmethod
    async def create_customer(created_by, full_name, email=None, phone=None, status="ACTIVE"):
        db = SessionLocal()

        customer = Customer(
            created_by=created_by,
            full_name=full_name,
            email=email,
            phone=phone,
            status=status
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)
        db.close()

        return customer

    @staticmethod
    async def get_all_customers():
        db = SessionLocal()
        customers = db.query(Customer).all()
        db.close()
        return customers

    @staticmethod
    async def get_by_id(customer_id):
        db = SessionLocal()
        customer = db.query(Customer).filter(Customer.id == customer_id).first()
        db.close()
        return customer

    @staticmethod
    async def get_by_email(email):
        db = SessionLocal()
        customer = db.query(Customer).filter(Customer.email == email).first()
        db.close()
        return customer

    @staticmethod
    async def update_customer(customer_id, full_name=None, email=None, phone=None, status=None):
        db = SessionLocal()
        customer = db.query(Customer).filter(Customer.id == customer_id).first()

        if customer is None:
            db.close()
            return None

        if full_name is not None:
            customer.full_name = full_name
        if email is not None:
            customer.email = email
        if phone is not None:
            customer.phone = phone
        if status is not None:
            customer.status = status

        db.commit()
        db.refresh(customer)
        db.close()

        return customer

    @staticmethod
    async def delete_customer(customer_id):
        db = SessionLocal()
        customer = db.query(Customer).filter(Customer.id == customer_id).first()

        if customer is None:
            db.close()
            return None

        db.delete(customer)
        db.commit()
        db.close()

        return True
