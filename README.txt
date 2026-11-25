JANASEVA - UPDATED FULL-STACK ROUND 2 PROTOTYPE

RUN
1. Extract this ZIP.
2. Open a terminal in the janaseva_round2 folder.
3. Create and activate a virtual environment:
   Windows: python -m venv .venv
            .venv\\Scripts\\activate
   macOS/Linux: python3 -m venv .venv
                source .venv/bin/activate
4. Install dependencies: pip install -r requirements.txt
5. Start: python app.py
6. Visit: http://127.0.0.1:5000

DEMO ACCOUNTS
Admin: admin@janaseva.demo / admin123
Sewage worker: sewage@janaseva.demo / worker123
Street Light worker: light@janaseva.demo / worker123
Water worker: water@janaseva.demo / worker123
Road worker: road@janaseva.demo / worker123
Garbage worker: garbage@janaseva.demo / worker123
Citizens: use Create account.

LATEST REQUESTED CHANGES
- District and Taluk are dropdowns.
- Gram Panchayat and Village are text fields; type them manually.
- Worker completion form asks for before and after photos and confirmation.
- Worker cannot close complaints. Worker submits evidence for citizen review.
- Citizen alone confirms and closes, or reopens with feedback and rating.
- Optional AI photo relevance check for the AFTER photo. To enable it, set OPENAI_API_KEY in your environment before running the app. It calls the OpenAI vision API (gpt-4o-mini). If no key is configured, it falls back to the worker's explicit confirmation; this is not AI verification.
- Admin can add workers with name, email, password and category.
- Admin can remove worker accounts when they have no active assigned complaints.
- Admin can remove duplicate links without deleting the original complaint record.
- Category-based automatic worker assignment, worker notifications, deadline extension request and admin decision, reminders, and complaint tracking remain included.
- Admin location-directory management has been removed as requested.

LOCATION DATA
District/Taluk choices are a starter demo list embedded in app.py. Verify official current district and taluk details before real deployment. Gram Panchayat and Village are entered manually.

DEMO / SECURITY
- SQLite database is created automatically on first launch.
- Uploaded photos are saved under static/uploads.
- Change demo passwords and SECRET_KEY before any real deployment.
- This is a local demonstration prototype. In-app notifications are stored in the database; SMS/WhatsApp push is not configured.
- AI photo matching is an assistive check, not proof of repair. Citizen verification remains the final closure step.
