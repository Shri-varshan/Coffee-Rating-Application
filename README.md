# Coffee Rating Application

A simple voting app where users can vote for their favorite coffee item and see the vote counts update live.

## Setup

1. Open PowerShell in `d:\PROJECTS\coffee-rating-app`
2. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Start the app:
   ```powershell
   python app.py
   ```
5. Open `http://127.0.0.1:5002` in your browser.

## Usage

- Click the vote button for any coffee item.
- The backend increments the vote count in SQLite.
- The page refreshes the vote totals from the server.
