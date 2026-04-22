from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from urllib.parse import quote_plus

password = quote_plus("pavi@123")  
engine = create_engine(f"postgresql+psycopg2://postgres:{password}@localhost:5432/postgres", echo=True)

Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    age = Column(Integer)

Base.metadata.create_all(engine)

def create_user(name, age):
    try:
        new_user = User(name=name, age=age)
        session.add(new_user)
        session.commit()
        print(f"Created User: {new_user.id} - {new_user.name}")
    except Exception as e:
        session.rollback()
        print("Error creating user:", e)

def read_users():
    try:
        users = session.query(User).all()
        if users:
            print("\n--- Users List ---")
            for user in users:
                print(f"{user.id}: {user.name}, {user.age}")
        else:
            print("No users found!")
    except Exception as e:
        print("Error reading users:", e)

def update_user(user_id, name=None, age=None):
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if user:
            if name:
                user.name = name
            if age:
                user.age = age
            session.commit()
            print(f"Updated User: {user.id} - {user.name}, {user.age}")
        else:
            print("User not found!")
    except Exception as e:
        session.rollback()
        print("Error updating user:", e)

def delete_user(user_id):
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if user:
            session.delete(user)
            session.commit()
            print(f"Deleted User ID: {user_id}")
        else:
            print("User not found!")
    except Exception as e:
        session.rollback()
        print("Error deleting user:", e)

def menu():
    while True:
        print("\n--- PostgreSQL CRUD Menu ---")
        print("1. Create User")
        print("2. Read Users")
        print("3. Update User")
        print("4. Delete User")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            age = input("Enter age: ").strip()
            if age.isdigit():
                create_user(name, int(age))
            else:
                print("Age must be a number.")
        elif choice == "2":
            read_users()
        elif choice == "3":
            user_id = input("Enter User ID to update: ").strip()
            if user_id.isdigit():
                name = input("Enter new name (or leave blank): ").strip() or None
                age = input("Enter new age (or leave blank): ").strip()
                age = int(age) if age.isdigit() else None
                update_user(int(user_id), name, age)
            else:
                print("Invalid User ID.")
        elif choice == "4":
            user_id = input("Enter User ID to delete: ").strip()
            if user_id.isdigit():
                delete_user(int(user_id))
            else:
                print("Invalid User ID.")
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please enter 1-5.")

if __name__ == "__main__":
    try:
        menu()
    finally:
        session.close()  