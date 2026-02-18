# M7 Drive - Setup Instructions

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation Steps

### 1. Extract Project
Extract the ZIP file to your desired location

### 2. Open Command Prompt
```cmd
cd path\to\M7 drive
```

### 3. Create Virtual Environment
```cmd
python -m venv venv
```

### 4. Activate Virtual Environment
```cmd
venv\Scripts\activate
```

### 5. Install Dependencies
```cmd
pip install -r requirements.txt
```

### 6. Run Migrations
```cmd
python manage.py migrate
```

### 7. Create Admin User (Optional)
```cmd
python manage.py createsuperuser
```

### 8. Run Server
```cmd
python manage.py runserver
```

### 9. Open Browser
Go to: http://127.0.0.1:8000/

---

## Tamil Instructions

### 1. ZIP file-ஐ extract செய்யுங்கள்

### 2. Command Prompt திறக்கவும்
```cmd
cd path\to\M7 drive
```

### 3. Virtual Environment உருவாக்கவும்
```cmd
python -m venv venv
```

### 4. Activate செய்யவும்
```cmd
venv\Scripts\activate
```

### 5. Packages install செய்யவும்
```cmd
pip install -r requirements.txt
```

### 6. Database setup செய்யவும்
```cmd
python manage.py migrate
```

### 7. Server run செய்யவும்
```cmd
python manage.py runserver
```

### 8. Browser-ல் திறக்கவும்
http://127.0.0.1:8000/

---

## Features
- ✅ File Upload/Download
- ✅ Folder Management
- ✅ 2TB Storage per user
- ✅ User Authentication
- ✅ Professional UI
- ✅ AWS S3 Cloud Storage Ready

---

## Troubleshooting

### Error: "python is not recognized"
Install Python from: https://www.python.org/downloads/

### Error: "No module named django"
Run: `pip install -r requirements.txt`

### Error: "Port already in use"
Run: `python manage.py runserver 8001`

---

## Support
For issues, check:
- Python version: `python --version`
- Pip version: `pip --version`
- Django installed: `pip show django`

---

## Project Structure
```
M7 drive/
├── drive/              # Main app
├── m7_drive/          # Settings
├── templates/         # HTML files
├── static/            # CSS, JS
├── media/             # Uploaded files
├── manage.py          # Django manager
└── requirements.txt   # Dependencies
```

---

## Default Settings
- Storage: 2TB per user
- Database: SQLite
- Storage Type: Local (can enable AWS S3)

---

Enjoy using M7 Drive! 🚀
