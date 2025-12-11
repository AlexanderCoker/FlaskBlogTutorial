# insert_admin.py
from app import create_app
from app.models import db, Admin

def insert_admin():
    app = create_app()

    with app.app_context():
        # Check if admin already exists
        existing = Admin.query.filter_by(username="admin").first()
        if existing:
            print("Admin user already exists.")
            return

        admin = Admin(username="admin", password="admin123")
        db.session.add(admin)
        db.session.commit()

        print("Default admin created successfully:")
        print("Username: admin")
        print("Password: admin123")

if __name__ == "__main__":
    insert_admin()
