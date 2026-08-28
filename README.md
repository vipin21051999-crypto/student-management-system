# 🎓 StudyFlow - Smart Student Study Planner & Productivity Dashboard

![StudyFlow Banner](https://img.shields.io/badge/StudyFlow-SaaS%20Productivity%20Planner-6366f1?style=for-the-badge&logo=graduation-cap)
![Tech Stack](https://img.shields.io/badge/Stack-Flask%20%7C%20SQLite%20%7C%20Vanilla%20JS%20%7C%20Chart.js-06b6d4?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge)

**StudyFlow** is a modern, high-performance, SaaS-inspired Student Productivity & Academic Management Application designed for BCA and college students. It provides a clean, single-page dashboard for tracking subjects, scheduling study sessions, managing assignment deadlines, tracking academic goals, timing focus sessions with a Pomodoro clock, and visualizing study statistics.

---

## ✨ Features Highlight

- 🏠 **Landing Page & Authentication**: Public landing page with features showcase, secure Werkzeug password hashing, session management, and password visibility toggle.
- 📊 **Main Student Dashboard**: Summary metrics (Study Time, Pending Tasks, Goal %, Subjects count), dynamic study streak flame, today's schedule preview, and smart study recommendations.
- 📚 **Subject Management**: Add, edit, delete, and monitor BCA subjects with custom weekly target hours and progress percentage bars.
- 📅 **Smart Study Schedule**: Schedule study sessions with priority tags and toggle between **Daily** and **Weekly** timetable views.
- 📝 **Assignment Tracker**: Comprehensive task management with status filter pills (Not Started, In Progress, Completed), priority badges, and automatic deadline warnings (🔴 Due Today, 🟠 Due Tomorrow, 🟢 Due in X Days).
- 🎯 **Academic Goals**: Set semester milestones with target values, progress update controls, and progress bars.
- ⏱️ **Pomodoro Focus Timer**: Distraction-free timer (25 min Focus, 5 min Short Break, 15 min Long Break) with SVG radial progress ring, Web Audio chime alerts, session logger modal, and automatic study time sync.
- 📊 **Analytics Dashboard**: Interactive Chart.js charts displaying weekly study hours breakdown, subject time distribution doughnut chart, and overall productivity metrics.
- 📅 **Upcoming Exams**: Exam schedule cards with real-time days remaining countdown timers and 7-day urgency alert badges.
- 🔔 **Notification System**: Header dropdown bell with unread counter badge, mark as read, and system notification alerts for upcoming exams and completed goals.
- 🌙 **Light / Dark Mode**: Seamless theme switching with CSS variables saved in `localStorage`.
- 📱 **100% Responsive Design**: Collapsible sidebar drawer for mobile devices and multi-column grid for desktop.

---

## 🛠️ Tech Stack

- **Frontend**: HTML5, Vanilla CSS3 (Custom Design System with CSS Tokens & Glassmorphism), Vanilla JavaScript (ES6 Modules)
- **Backend**: Python 3.10+, Flask 3.0+
- **Database**: SQLite3 (File-based, zero setup)
- **Charts**: Chart.js 4+
- **Icons**: Font Awesome 6
- **Testing**: pytest

---

## 📁 Professional Project Structure

```
smart student study planner/
├── app/
│   ├── __init__.py            # Flask app factory & blueprint registration
│   ├── database/
│   │   ├── schema.sql         # SQLite DDL database schema
│   │   ├── db.py              # SQLite connection helper & teardown
│   │   └── seed.py            # BCA 1st-Year default seed script
│   ├── routes/
│   │   ├── auth.py            # Auth APIs (login, register, logout, me)
│   │   ├── dashboard.py       # Aggregated dashboard metrics & recommendations API
│   │   ├── subjects.py        # Subjects CRUD API
│   │   ├── schedule.py        # Study sessions CRUD API
│   │   ├── assignments.py     # Assignments CRUD API
│   │   ├── goals.py           # Goals CRUD API
│   │   ├── focus.py           # Pomodoro timer logging API
│   │   ├── analytics.py       # Chart.js analytics API
│   │   ├── exams.py           # Upcoming exams API
│   │   └── notifications.py   # Notifications system API
│   ├── services/
│   │   ├── recommender.py     # Smart study recommendation engine
│   │   └── streak.py          # Dynamic consecutive study streak calculator
│   └── utils/
│       ├── auth_helpers.py    # Login required decorator & password hashing
│       └── validators.py      # Input validation utilities
├── templates/
│   ├── index.html             # Public Landing Page
│   ├── login.html             # Auth Login Page
│   ├── register.html          # Auth Registration Page
│   └── dashboard.html         # Main Web Application SPA Interface
├── static/
│   ├── css/
│   │   ├── theme.css          # Design tokens & Light/Dark themes
│   │   ├── main.css           # Base styles, sidebar, header, layout
│   │   ├── components.css     # Buttons, modals, toasts, skeleton loaders
│   │   └── dashboard.css      # SaaS cards, timer ring, charts styling
│   └── js/
│       ├── app.js             # Core router, state manager, toast & theme controllers
│       ├── auth.js            # Login/Register AJAX handlers
│       ├── dashboard.js       # Dashboard overview controller
│       ├── subjects.js        # Subjects CRUD controller
│       ├── schedule.js        # Schedule controller
│       ├── assignments.js     # Assignment tracker controller
│       ├── goals.js           # Goals tracker controller
│       ├── focus.js           # Pomodoro focus timer controller
│       ├── analytics.js       # Chart.js rendering controller
│       ├── exams.js           # Exams countdown controller
│       └── notifications.js   # Notifications controller
├── tests/
│   ├── test_auth.py           # Auth API test cases
│   ├── test_subjects.py       # Subjects CRUD test cases
│   └── test_assignments.py    # Assignments & streak test cases
├── docs/
│   └── viva_guide.md          # BCA 1st-Year Viva Q&A Guide
├── app.py                     # Entry point application runner
├── requirements.txt           # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

---

## ⚡ Quick Start & Setup Instructions

### Prerequisites
- Python 3.9 or higher installed on your system.

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/smart-student-study-planner.git
   cd smart-student-study-planner
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open in Web Browser:**
   Navigate to `http://127.0.0.1:5000` in your web browser.

---

## 🔑 Demo Login Credentials

The application automatically seeds realistic BCA 1st-Year demo data on first launch:

- **Email**: `rahul@example.com`
- **Password**: `password123`

You can also click the **"Fill Demo"** button on the login page for instant access!

---

## 🧪 Running Automated Tests

Run `pytest` to execute all backend unit test suites:

```bash
python -m pytest tests/
```

---

## 🔮 Future Enhancements

- 🤖 **AI Study Assistant**: Integration with Gemini API for automated syllabus breakdown.
- 📧 **Email Reminders**: Automated email notifications for assignment deadlines.
- 📅 **Google Calendar Sync**: Two-way sync with Google Calendar API.
- 📱 **Progressive Web App (PWA)**: Offline support and mobile installation.

---

## 📜 License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.
