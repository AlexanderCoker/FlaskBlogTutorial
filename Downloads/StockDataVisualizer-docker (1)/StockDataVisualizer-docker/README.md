<h1 align="center">🚍 Mizzou Bus Reservation System</h1>
<p align="center">A Flask-based web application running in Docker for managing student bus reservations.</p>

<p align="center">
  <b>Built for IT4320 – Software Engineering</b><br>
  Fully containerized • Admin Portal • Seating Chart • SQLite + SQLAlchemy ORM
</p>

---

## 📘 Overview

This project is a **menu-driven reservation system** created for a trip to a hackathon.  
Students reserve seats on a 48-seat bus (12 rows × 4 seats). Admins can view reservations, seating charts, total sales, and delete entries.

The system uses:
- **Flask (Blueprint Architecture)**
- **SQLAlchemy ORM**
- **SQLite Database**
- **Docker & Docker Compose**
- **Gunicorn (production WSGI server)**

All UI pages follow a simple **Mizzou-style aesthetic**.

---

## 🧩 Features

### 🎫 Student Features
- Reserve a seat (row + column)
- Auto-generated **eTicket number**
- Live **X/O seating chart**
- Confirmation message inline on the page

### 🔐 Admin Features
- Admin login portal
- Dashboard with:
  - Reservation list
  - Seat locations
  - **Total sales** calculated from the cost matrix
  - Delete reservation buttons
- Seating chart showing passenger names

### 🧮 Pricing Matrix

```python
def get_cost_matrix():
    return [[100, 75, 50, 100] for _ in range(12)]
```
### 📁Project Structure
```
app/
 ├── templates/
 │    ├── base.html
 │    ├── index.html
 │    ├── reserve.html
 │    ├── admin_login.html
 │    ├── admin_dashboard.html
 │    └── seating_chart.html
 │
 ├── static/
 │    └── style.css
 │
 ├── models.py
 ├── seating.py
 ├── routes_reservations.py
 └── __init__.py

reservations.db
run.py
Dockerfile
docker-compose.yml
insert_admin.py
README.md
```

### 🛠️Installation & Setup (Docker)

## 1️⃣Build the Docker image
```
docker compose build
```
## 2️⃣Start the container
```
docker compose up
```
The app will run at:
```
http://localhost:5000
```
## 3️⃣Create the admin account
```
docker compose exec web python insert_admin.py
```
Default admin login:
```
username: admin
password: admin123
```
### 🚀Usage
## 🏠Home Page
Navigate to:
```
http://localhost:5000/
```
Options include:
-Reserve a Seat
-Admin Login

## 🎫Reserve a Seat
```
/reserve
```
Features:
-X/O seating map
-Seat reservation form
-Automatic eTicket creation
-Immediate confirmation message on the same page

## 🔐Admin Login
```
/admin/login
```
Enter the admin credentials you created.

## 🖥️Admin Dashboard
```
/admin
```
Includes:
-List of reservations
-Seat location
-Price based on cost matrix
-Total sales
-Delete functionality
-Link to seating chart/flight chart

## 🪑Seating Chart (Admin Only)
```
/seating
```
Shows a 12×4 grid with each reserved seat labeled with the passenger’s name.

## 🧪Running Without Docker (Optional)
Install dependencies:
```
pip install -r requirements.txt
```

Run the app:
```
python run.py
```

### 📝Assignment Requirements Checklist
Requirement	Status
Flask app in Docker	✅
Menu-driven system	✅
Reservation form	✅
Seat map	✅
Admin login	✅
Seating chart	✅
Total sales	✅
DB insertion	✅
Delete option	✅
Reservation code	✅
All pages link back to main menu	✅

## 📜Credits
Developed by Alexander Coker
README and HTML development assistance by ChatGPT