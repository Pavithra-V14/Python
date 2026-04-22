# E:\MongoDB\bin\mongod.exe --config E:\MongoDB\mongod.cfg
# E:\MongoDB\mongosh\bin\mongosh.exe --host 127.0.0.1 --port 27017

from pymongo import MongoClient
from bson.objectid import ObjectId

try:
    client = MongoClient("mongodb://127.0.0.1:27017/")  
    db = client['test']  
    users = db['users']  
    print("Connected to MongoDB")
except Exception as e:
    print("Could not connect to MongoDB:", e)
    exit(1)
    
def create_user(name, age):
    try:
        result = users.insert_one({"name": name, "age": age})
        print(f"Created User with ID: {result.inserted_id}")
    except Exception as e:
        print("Error creating user:", e)

def read_users():
    try:
        all_users = list(users.find())
        if all_users:
            print("\n--- Users List ---")
            for user in all_users:
                print(f"{user['_id']}: {user['name']}, {user['age']}")
        else:
            print("No users found!")
    except Exception as e:
        print("Error reading users:", e)

def update_user(user_id, name=None, age=None):
    try:
        query = {"_id": ObjectId(user_id)}
        new_values = {}
        if name:
            new_values["name"] = name
        if age:
            new_values["age"] = age
        if not new_values:
            print("Nothing to update.")
            return
        result = users.update_one(query, {"$set": new_values})
        if result.matched_count:
            print(f"Updated User ID: {user_id}")
        else:
            print("User not found!")
    except Exception as e:
        print("Error updating user:", e)

def delete_user(user_id):
    try:
        result = users.delete_one({"_id": ObjectId(user_id)})
        if result.deleted_count:
            print(f"Deleted User ID: {user_id}")
        else:
            print("User not found!")
    except Exception as e:
        print("Error deleting user:", e)

def menu():
    while True:
        print("\n--- MongoDB CRUD Menu ---")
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
            name = input("Enter new name (or leave blank): ").strip() or None
            age = input("Enter new age (or leave blank): ").strip()
            age = int(age) if age.isdigit() else None
            update_user(user_id, name, age)
        elif choice == "4":
            user_id = input("Enter User ID to delete: ").strip()
            delete_user(user_id)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Enter 1-5.")

if __name__ == "__main__":
    try:
        menu()
    finally:
        client.close()