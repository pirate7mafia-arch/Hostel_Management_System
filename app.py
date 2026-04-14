# ============================================================
# NivasSync - Smart Hostel Management System
# app.py - Main Flask Application File
# BCA 2nd Year Project | File Handling with JSON
# ============================================================

from flask import Flask, render_template, request, redirect, url_for, session, flash
import json       # For reading and writing JSON files
import os         # For file path operations
from datetime import datetime  # For getting current date and time

# Create Flask app object
app = Flask(__name__)

# Secret key is needed for session management (login/logout)
app.secret_key = "nivasync_secret_2025"

# ============================================================
# HELPER FUNCTIONS - For File Handling (Read & Write JSON)
# ============================================================

def read_json(filename):
    """
    This function reads data from a JSON file.
    It uses exception handling to avoid crashes if file is missing or broken.
    """
    try:
        # Build the file path: data/filename.json
        filepath = os.path.join('data', filename)

        # Open the file in read mode
        with open(filepath, 'r') as file:
            data = json.load(file)   # Parse JSON into Python list/dict
        return data

    except FileNotFoundError:
        # If the file does not exist
        print(f"ERROR: File '{filename}' not found in /data folder.")
        return []

    except json.JSONDecodeError:
        # If the file content is not valid JSON
        print(f"ERROR: File '{filename}' has invalid JSON format.")
        return []

    except Exception as e:
        # Catch any other unexpected error
        print(f"UNEXPECTED ERROR while reading '{filename}': {e}")
        return []


def write_json(filename, data):
    """
    This function writes/saves data to a JSON file.
    Returns True if successful, False if any error occurs.
    """
    try:
        filepath = os.path.join('data', filename)

        # Open the file in write mode and save the data
        with open(filepath, 'w') as file:
            json.dump(data, file, indent=4)  # indent=4 makes JSON readable
        return True

    except PermissionError:
        # If the program doesn't have permission to write to the file
        print(f"ERROR: No permission to write to '{filename}'.")
        return False

    except Exception as e:
        print(f"UNEXPECTED ERROR while writing '{filename}': {e}")
        return False


def get_next_id(data_list):
    """
    Helper to generate the next ID number for a new record.
    Finds the maximum existing ID and adds 1.
    """
    if len(data_list) == 0:
        return 1  # Start from 1 if list is empty
    return max(item['id'] for item in data_list) + 1


# ============================================================
# ROUTE 1: HOME PAGE
# ============================================================

@app.route('/')
def index():
    """Shows the main home/landing page of NivasSync"""
    return render_template('index.html')


# ============================================================
# ROUTE 2: LOGIN PAGE
# ============================================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    GET  -> Show the login form
    POST -> Validate the credentials and login
    """

    # If user is already logged in, redirect them to their dashboard
    if 'user_id' in session:
        if session['role'] == 'admin':
            return redirect(url_for('admin_dashboard'))
        else:
            return redirect(url_for('student_dashboard'))

    if request.method == 'POST':
        try:
            # Get the form data submitted by user
            user_id   = request.form.get('user_id', '').strip()
            password  = request.form.get('password', '').strip()
            role      = request.form.get('role', 'student')  # student or admin tab

            # Basic validation - check if fields are empty
            if not user_id or not password:
                flash("Please enter both ID and Password!", "error")
                return render_template('login.html')

            # Read all users from users.json file
            users = read_json('users.json')

            if not users:
                flash("System error: Cannot load user data.", "error")
                return render_template('login.html')

            # Check if the entered ID and password match any user
            logged_in_user = None
            for user in users:
                if user['id'] == user_id and user['password'] == password and user['role'] == role:
                    logged_in_user = user
                    break

            if logged_in_user:
                # SUCCESS: Save user info in session
                session['user_id'] = logged_in_user['id']
                session['role']    = logged_in_user['role']
                flash("Login successful! Welcome to NivasSync.", "success")

                # Redirect based on role
                if logged_in_user['role'] == 'admin':
                    return redirect(url_for('admin_dashboard'))
                else:
                    return redirect(url_for('student_dashboard'))
            else:
                # FAILED: Wrong ID or password
                flash("Invalid ID or Password. Please try again!", "error")
                return render_template('login.html')

        except Exception as e:
            # Catch unexpected errors during login
            print(f"Login Error: {e}")
            flash("An unexpected error occurred. Please try again.", "error")
            return render_template('login.html')

    # GET request: just show the login page
    return render_template('login.html')


# ============================================================
# ROUTE 3: LOGOUT
# ============================================================

@app.route('/logout')
def logout():
    """Clears the session and logs the user out"""
    try:
        session.clear()  # Remove all session data
        flash("You have been logged out successfully.", "success")
    except Exception as e:
        print(f"Logout Error: {e}")
    return redirect(url_for('login'))


# ============================================================
# ROUTE 4: STUDENT DASHBOARD
# ============================================================

@app.route('/student-dashboard')
def student_dashboard():
    """Shows the student's personal dashboard after login"""

    # Check if student is logged in
    if 'user_id' not in session or session['role'] != 'student':
        flash("Please login first!", "error")
        return redirect(url_for('login'))

    try:
        roll_no = session['user_id']

        # Read all data files
        students   = read_json('students.json')
        fees       = read_json('fees.json')
        attendance = read_json('attendance.json')

        # Find this student's data from the lists
        student_data    = None
        fee_data        = None
        attendance_data = None

        for s in students:
            if s['roll_no'] == roll_no:
                student_data = s
                break

        for f in fees:
            if f['roll_no'] == roll_no:
                fee_data = f
                break

        for a in attendance:
            if a['roll_no'] == roll_no:
                attendance_data = a
                break

        # If student record not found
        if not student_data:
            flash("Student record not found!", "error")
            return redirect(url_for('login'))

        return render_template('student_dashboard.html',
                               student=student_data,
                               fee=fee_data,
                               attendance=attendance_data)

    except Exception as e:
        print(f"Dashboard Error: {e}")
        flash("Error loading dashboard. Please try again.", "error")
        return redirect(url_for('login'))


# ============================================================
# ROUTE 5: ADMIN DASHBOARD (Simple)
# ============================================================

@app.route('/admin-dashboard')
def admin_dashboard():
    """Admin dashboard - shows all student stats"""

    if 'user_id' not in session or session['role'] != 'admin':
        flash("Admin access required!", "error")
        return redirect(url_for('login'))

    try:
        students   = read_json('students.json')
        complaints = read_json('complaints.json')
        notices    = read_json('notices.json')
        fees       = read_json('fees.json')

        # Count pending complaints
        pending_complaints = [c for c in complaints if c['status'] == 'Pending']

        # Count unpaid fees
        pending_fees = [f for f in fees if f['status'] == 'Pending']

        return render_template('admin_dashboard.html',
                               students=students,
                               complaints=complaints,
                               notices=notices,
                               pending_complaints=len(pending_complaints),
                               pending_fees=len(pending_fees))

    except Exception as e:
        print(f"Admin Dashboard Error: {e}")
        flash("Error loading admin dashboard.", "error")
        return redirect(url_for('login'))


# ============================================================
# ROUTE 6: ABOUT PAGE
# ============================================================

@app.route('/about')
def about():
    """Shows the About Us page"""
    return render_template('about.html')


# ============================================================
# ROUTE 7: CONTACT PAGE
# ============================================================

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """
    GET  -> Show the contact form
    POST -> Save the submitted form data to contacts.json
    """
    if request.method == 'POST':
        try:
            # Get all form fields
            name    = request.form.get('name', '').strip()
            roll_no = request.form.get('roll_no', '').strip()
            email   = request.form.get('email', '').strip()
            subject = request.form.get('subject', '').strip()
            message = request.form.get('message', '').strip()

            # Validation: Check for empty fields
            if not name or not email or not subject or not message:
                flash("Please fill all required fields!", "error")
                return render_template('contact.html')

            # Read existing contacts
            contacts = read_json('contacts.json')

            # Create a new contact entry (dictionary)
            new_contact = {
                "id"      : get_next_id(contacts),
                "name"    : name,
                "roll_no" : roll_no,
                "email"   : email,
                "subject" : subject,
                "message" : message,
                "date"    : datetime.now().strftime("%Y-%m-%d"),
                "time"    : datetime.now().strftime("%I:%M %p")
            }

            # Append the new entry and save
            contacts.append(new_contact)

            if write_json('contacts.json', contacts):
                flash("Your message has been sent successfully! We will reply soon.", "success")
            else:
                flash("Error saving your message. Please try again.", "error")

        except Exception as e:
            print(f"Contact Form Error: {e}")
            flash("An error occurred. Please try again.", "error")

    return render_template('contact.html')


# ============================================================
# ROUTE 8: MESS MENU PAGE
# ============================================================

@app.route('/mess-menu')
def mess_menu():
    """Shows the weekly mess menu"""
    try:
        menu     = read_json('mess_menu.json')
        feedback = read_json('feedback.json')

        # Show only last 5 feedbacks (recent ones first)
        recent_feedback = feedback[-5:]
        recent_feedback.reverse()  # Most recent first

        return render_template('mess.html', menu=menu, feedback=recent_feedback)

    except Exception as e:
        print(f"Mess Menu Error: {e}")
        flash("Error loading mess menu.", "error")
        return render_template('mess.html', menu={}, feedback=[])


# ============================================================
# ROUTE 9: SUBMIT MESS FEEDBACK
# ============================================================

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    """Saves mess food feedback to feedback.json"""

    # User must be logged in to submit feedback
    if 'user_id' not in session:
        flash("Please login to submit feedback!", "error")
        return redirect(url_for('mess_menu'))

    try:
        rating  = request.form.get('rating', '0')
        comment = request.form.get('comment', '').strip()

        # Validate rating
        rating = int(rating)
        if rating < 1 or rating > 5:
            flash("Please select a rating between 1 and 5.", "error")
            return redirect(url_for('mess_menu'))

        if not comment:
            flash("Please write a comment before submitting.", "error")
            return redirect(url_for('mess_menu'))

        # Get student name from students.json
        students = read_json('students.json')
        student_name = session['user_id']  # default to roll_no
        for s in students:
            if s['roll_no'] == session['user_id']:
                student_name = s['name']
                break

        # Read existing feedback list
        feedback_list = read_json('feedback.json')

        # Create new feedback entry
        new_feedback = {
            "id"           : get_next_id(feedback_list),
            "roll_no"      : session['user_id'],
            "student_name" : student_name,
            "rating"       : rating,
            "comment"      : comment,
            "date"         : datetime.now().strftime("%Y-%m-%d"),
            "time"         : datetime.now().strftime("%I:%M %p")
        }

        feedback_list.append(new_feedback)

        if write_json('feedback.json', feedback_list):
            flash("Thank you for your feedback!", "success")
        else:
            flash("Error saving feedback. Please try again.", "error")

    except ValueError:
        # If rating is not a valid number
        flash("Invalid rating value. Please try again.", "error")

    except Exception as e:
        print(f"Feedback Error: {e}")
        flash("An unexpected error occurred.", "error")

    return redirect(url_for('mess_menu'))


# ============================================================
# ROUTE 10: COMPLAINTS PAGE
# ============================================================

@app.route('/complaints', methods=['GET', 'POST'])
def complaints():
    """
    GET  -> Show complaint form and list of student's complaints
    POST -> Save new complaint to complaints.json
    """

    if 'user_id' not in session or session['role'] != 'student':
        flash("Please login as student to access complaints.", "error")
        return redirect(url_for('login'))

    if request.method == 'POST':
        try:
            # Get form data
            student_name = request.form.get('student_name', '').strip()
            roll_no      = request.form.get('roll_no', '').strip()
            room_no      = request.form.get('room_no', '').strip()
            category     = request.form.get('category', '').strip()
            title        = request.form.get('title', '').strip()
            description  = request.form.get('description', '').strip()
            urgency      = request.form.get('urgency', 'Low').strip()

            # Validation
            if not title or not description or not category:
                flash("Please fill all required fields!", "error")
            else:
                # Read existing complaints
                complaint_list = read_json('complaints.json')

                # Create new complaint
                new_complaint = {
                    "id"           : get_next_id(complaint_list),
                    "roll_no"      : roll_no,
                    "student_name" : student_name,
                    "room_no"      : room_no,
                    "category"     : category,
                    "title"        : title,
                    "description"  : description,
                    "urgency"      : urgency,
                    "status"       : "Pending",   # Default status
                    "date"         : datetime.now().strftime("%Y-%m-%d"),
                    "time"         : datetime.now().strftime("%I:%M %p")
                }

                complaint_list.append(new_complaint)

                if write_json('complaints.json', complaint_list):
                    flash("Complaint submitted successfully!", "success")
                else:
                    flash("Error saving complaint. Try again.", "error")

        except Exception as e:
            print(f"Complaint Submit Error: {e}")
            flash("An error occurred while submitting.", "error")

    try:
        # Load student info to pre-fill the form
        students       = read_json('students.json')
        complaint_list = read_json('complaints.json')

        student_data = None
        for s in students:
            if s['roll_no'] == session['user_id']:
                student_data = s
                break

        # Filter only this student's complaints
        my_complaints = [c for c in complaint_list if c['roll_no'] == session['user_id']]

        return render_template('complaints.html',
                               student=student_data,
                               my_complaints=my_complaints)

    except Exception as e:
        print(f"Complaints Load Error: {e}")
        flash("Error loading complaints page.", "error")
        return render_template('complaints.html', student=None, my_complaints=[])


# ============================================================
# ROUTE 11: NOTICES PAGE
# ============================================================

@app.route('/notices')
def notices():
    """Shows the notice board with filter options"""
    try:
        notice_list = read_json('notices.json')

        # Get filter value from URL query parameter (?filter=Exam)
        filter_by = request.args.get('filter', 'All')

        if filter_by != 'All':
            # Filter notices by category
            filtered = [n for n in notice_list if n['category'] == filter_by]
        else:
            filtered = notice_list

        # Sort: Pinned notices come first
        filtered.sort(key=lambda x: x['pinned'], reverse=True)

        return render_template('notices.html',
                               notices=filtered,
                               active_filter=filter_by)

    except Exception as e:
        print(f"Notices Error: {e}")
        flash("Error loading notices.", "error")
        return render_template('notices.html', notices=[], active_filter='All')


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def page_not_found(e):
    """Custom 404 Page Not Found error page"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Custom 500 Internal Server Error page"""
    return render_template('404.html'), 500


# ============================================================
# RUN THE APPLICATION
# ============================================================

if __name__ == '__main__':
    # debug=True means Flask shows errors on browser (only for development)
    app.run(debug=True)
