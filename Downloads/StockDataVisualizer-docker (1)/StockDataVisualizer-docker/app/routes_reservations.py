from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models import db, Reservation, Admin
from app.seating import get_cost_matrix
import uuid

# This blueprint handles ALL reservation system routes
reservations_bp = Blueprint("reservations", __name__)


# ---------------------------------------------------------
# Helper: Build X/O seating chart (12 rows × 4 columns)
# ---------------------------------------------------------
def get_seat_status():
    """
    Returns a 12x4 matrix of 'O' (available) and 'X' (reserved) seats.
    """
    seat_status = [['O' for _ in range(4)] for _ in range(12)]
    reservations = Reservation.query.all()

    for r in reservations:
        seat_status[r.seatRow - 1][r.seatColumn - 1] = 'X'

    return seat_status


# ---------------------------------------------------------
# Homepage (Main Menu)
# ---------------------------------------------------------
@reservations_bp.route("/")
def index():
    return render_template("index.html")


# ---------------------------------------------------------
# Reserve a Seat
# Displays seat map AND handles reservations
# ---------------------------------------------------------
@reservations_bp.route("/reserve", methods=["GET", "POST"])
def reserve():
    seat_status = get_seat_status()

    if request.method == "POST":
        first = request.form["first_name"].strip()
        last = request.form["last_name"].strip()
        row = int(request.form["row"])
        col = int(request.form["column"])

        # Check for existing reservation
        existing = Reservation.query.filter_by(seatRow=row, seatColumn=col).first()
        if existing:
            flash("Seat is already taken!", "danger")
            return render_template("reserve.html", seat_status=seat_status)

        # Determine seat price from cost matrix
        cost_matrix = get_cost_matrix()
        price = cost_matrix[row - 1][col - 1]  # used for total sales later if needed

        # Reservation code → maps to eTicketNumber
        code = str(uuid.uuid4())[:8].upper()

        # Save reservation
        new_res = Reservation(
            passengerName=f"{first} {last}",
            seatRow=row,
            seatColumn=col,
            eTicketNumber=code
        )

        db.session.add(new_res)
        db.session.commit()

        # Refresh seating chart
        seat_status = get_seat_status()

        success_message = (
            f"Congratulations {first}! Row: {row}, Seat: {col} is now reserved for you. "
            "Enjoy your trip!"
        )

        return render_template(
            "reserve.html",
            success_message=success_message,
            code=code,
            seat_status=seat_status
        )

    # GET → Just show form + seat chart
    return render_template("reserve.html", seat_status=seat_status)


# ---------------------------------------------------------
# Admin Login
# ---------------------------------------------------------
@reservations_bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        admin = Admin.query.filter_by(username=username, password=password).first()

        if admin:
            session["admin"] = True
            return redirect(url_for("reservations.admin_dashboard"))
        else:
            flash("Invalid username or password.", "danger")

    return render_template("admin_login.html")


# ---------------------------------------------------------
# Admin Dashboard
# ---------------------------------------------------------
@reservations_bp.route("/admin")
def admin_dashboard():
    if not session.get("admin"):
        return redirect(url_for("reservations.admin_login"))

    reservations = Reservation.query.all()
    cost_matrix = get_cost_matrix()

    rows = []
    total_sales = 0

    for r in reservations:
        price = cost_matrix[r.seatRow - 1][r.seatColumn - 1]
        total_sales += price
        rows.append({"reservation": r, "price": price})

    return render_template(
        "admin_dashboard.html",
        rows=rows,
        total_sales=total_sales
    )



# ---------------------------------------------------------
# Delete a reservation
# ---------------------------------------------------------
@reservations_bp.route("/admin/delete/<int:id>")
def delete_reservation(id):
    if not session.get("admin"):
        return redirect(url_for("reservations.admin_login"))

    res = Reservation.query.get(id)
    if res:
        db.session.delete(res)
        db.session.commit()

    return redirect(url_for("reservations.admin_dashboard"))


# ---------------------------------------------------------
# Seating Chart (Admin-only, with names)
# ---------------------------------------------------------
@reservations_bp.route("/seating")
def seating_chart():
    if not session.get("admin"):
        return redirect(url_for("reservations.admin_login"))

    reservations = Reservation.query.all()

    seat_map = [[None for _ in range(4)] for _ in range(12)]
    for r in reservations:
        seat_map[r.seatRow - 1][r.seatColumn - 1] = r.passengerName

    return render_template("seating_chart.html", seat_map=seat_map)
