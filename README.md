# NivasSync - Smart Hostel Management System
## BCA 2nd Year Project | Python Flask + File Handling

---

## 📁 Project Structure

```
nivasync/
├── app.py                    ← Main Flask Application (Backend)
├── data/
│   ├── users.json            ← Login credentials
│   ├── students.json         ← Student profiles
│   ├── fees.json             ← Fee payment status
│   ├── attendance.json       ← Monthly attendance
│   ├── complaints.json       ← Student complaints
│   ├── notices.json          ← Hostel notices
│   ├── mess_menu.json        ← Weekly mess menu
│   ├── feedback.json         ← Mess feedback
│   └── contacts.json         ← Contact form submissions
├── static/
│   ├── css/style.css         ← All page styles
│   └── js/main.js            ← JavaScript for interactivity
└── templates/
    ├── base.html             ← Shared navbar + footer
    ├── login.html            ← Login page
    ├── index.html            ← Home page
    ├── about.html            ← About us page
    ├── contact.html          ← Contact page
    ├── student_dashboard.html ← Student dashboard
    ├── admin_dashboard.html  ← Admin dashboard
    ├── mess.html             ← Mess menu + feedback
    ├── complaints.html       ← Complaint form + list
    ├── notices.html          ← Notice board
    └── 404.html              ← Error page
```

---

## ⚙️ How to Run the Project

### Step 1: Install Python
Make sure Python 3 is installed on your computer.

### Step 2: Install Flask
Open terminal/command prompt and run:
```
pip install flask
```

### Step 3: Run the Application
Navigate to the nivasync folder and run:
```
python app.py
```

### Step 4: Open in Browser
Open your browser and go to:
```
http://127.0.0.1:5000
```

---

## 🔐 Demo Login Credentials

| Role    | ID           | Password  |
|---------|--------------|-----------|
| Student | BCA2023001   | pass123   |
| Student | BCA2023002   | pass456   |
| Student | BCA2023003   | pass789   |
| Admin   | ADMIN01      | admin123  |

---

## 📄 Pages Available

| Page               | URL               | Access     |
|--------------------|-------------------|------------|
| Home               | /                 | Public     |
| Login              | /login            | Public     |
| About Us           | /about            | Public     |
| Mess Menu          | /mess-menu        | Public     |
| Notice Board       | /notices          | Public     |
| Contact Us         | /contact          | Public     |
| Student Dashboard  | /student-dashboard| Student    |
| Complaints         | /complaints       | Student    |
| Admin Dashboard    | /admin-dashboard  | Admin      |

---

## 🛡️ Exception Handling Used

- `FileNotFoundError` → If JSON file is missing
- `json.JSONDecodeError` → If JSON is corrupted
- `PermissionError` → If file cannot be written
- `ValueError` → If rating is not a valid number
- General `Exception` → Catch-all for unexpected errors
- Flask `@app.errorhandler(404)` → Custom 404 page
- Flask `@app.errorhandler(500)` → Custom 500 page

---

## 💡 Tech Stack

- **Backend:** Python 3, Flask
- **Data Storage:** JSON files (NO database)
- **Frontend:** HTML5, CSS3, JavaScript
- **Icons:** Font Awesome 6
- **Fonts:** Google Fonts (Poppins)
- **Session:** Flask sessions for login/logout

---

*Made with ❤️ for BCA 2nd Year Viva | NivasSync 2025*
