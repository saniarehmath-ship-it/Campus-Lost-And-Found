# Campus Lost & Found Portal

A beginner-friendly Flask and SQLite web application for reporting and searching lost or found items on a campus.

## Features
- Submit a Lost or Found item report.
- Add item name, description, category, location, date and contact details.
- Search by item name, description or location.
- Filter reports by Lost or Found.
- View total, lost and found report counts.
- Delete a report.
- Store records locally using SQLite.

## Run on Windows
1. Extract this ZIP.
2. Open the `campus_lost_found` folder.
3. Open PowerShell in this folder using the address bar (`powershell`) or right-click > Open in Terminal.
4. Create an environment: `python -m venv venv`
5. Install Flask: `.env\Scripts\python.exe -m pip install -r requirements.txt`
6. Run: `.env\Scripts\python.exe app.py`
7. Open `http://127.0.0.1:5000` in your browser.

The `lost_found.db` file is created automatically.

## GitHub
Create an empty repository and run these commands in this project folder:
```
git init
git add .
git commit -m "Initial Campus Lost and Found project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your repository URL.

Use fictional contact details during demonstrations. This is an academic prototype, not a production campus service.
