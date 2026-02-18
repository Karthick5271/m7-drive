# How to Share M7 Drive Project

## Method 1: ZIP File (Simple)

### Step 1: Create ZIP File
1. Project folder-க்கு போங்கள்: `D:\git\M7 drive`
2. Right click → "Send to" → "Compressed (zipped) folder"
3. ZIP file உருவாகும்: `M7 drive.zip`

### Step 2: Share
- Email, WhatsApp, Google Drive, USB drive மூலம் அனுப்பலாம்

### Step 3: Receiver Setup
Receiver இதை செய்யணும்:

1. ZIP file-ஐ extract செய்யணும்
2. Python install செய்யணும் (python.org)
3. Command prompt open செய்து:
```cmd
cd path\to\M7 drive
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## Method 2: GitHub (Professional)

### Step 1: Create GitHub Account
- https://github.com போய் account உருவாக்கவும்

### Step 2: Upload to GitHub
```cmd
cd D:\git\M7 drive
git init
git add .
git commit -m "Initial commit - M7 Drive Project"
git branch -M main
git remote add origin https://github.com/your-username/m7-drive.git
git push -u origin main
```

### Step 3: Share Link
- GitHub repository link share செய்யுங்கள்
- Example: https://github.com/your-username/m7-drive

### Step 4: Receiver Setup
```cmd
git clone https://github.com/your-username/m7-drive.git
cd m7-drive
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## Important Files to Include

✅ Include:
- All Python files (.py)
- Templates folder
- Static folder
- requirements.txt
- README.md
- manage.py

❌ Don't Include (Already in .gitignore):
- venv/ folder
- db.sqlite3 (database)
- media/ folder (uploaded files)
- __pycache__/ folders
- .env file (has AWS keys)

---

## Quick Share Instructions (Tamil)

### ZIP Method:
1. Project folder-ஐ right click செய்யுங்கள்
2. "Send to" → "Compressed (zipped) folder"
3. ZIP file-ஐ share செய்யுங்கள்

### Receiver:
1. ZIP extract செய்யுங்கள்
2. Python install செய்யுங்கள்
3. Commands run செய்யுங்கள் (மேலே உள்ளது)

---

## File Size
- Without venv/media: ~5-10 MB
- With venv: ~100-200 MB
- Recommend: Share without venv folder

---

## Support
Receiver-க்கு problems வந்தா:
1. Python version check: `python --version` (3.8+)
2. Pip install: `pip install -r requirements.txt`
3. Migrations: `python manage.py migrate`
4. Run: `python manage.py runserver`
