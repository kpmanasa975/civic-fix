JANASEVA / CIVIC FIX - ROUND 2 PROTOTYPE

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

TESTS
Run the isolated Flask tests with:
    python -m unittest discover -s tests -v
The tests use a temporary SQLite database and upload directory; they do not
modify janaseva.db or the existing photos.

DEMO ACCOUNTS
These accounts are created only when running locally, not in production.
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
- Citizen reports are available through a text form or a guided voice assistant
  in English, Hindi, and Kannada. Category and priority suggestions run locally.
- Similar open reports from the same district, taluk, village, and category can
  be grouped while each citizen keeps a separate reference ID.
- Dashboard summaries, report history, department routing, and staff status
  updates are included. Reporting and assignment are demo records only.
- Offline drafts and queued reports are stored in the browser on that device.
  Queued reports synchronize only after a citizen signs in and reconnects.
  A local save is not a server-confirmed report.
- Optional location coordinates and citizen photos can be attached. Location
  permission is optional.

LOCATION DATA
District/Taluk choices are a starter demo list embedded in app.py. Verify official current district and taluk details before real deployment. Gram Panchayat and Village are entered manually.

DEMO / SECURITY
- SQLite database is created automatically on first launch.
- Uploaded photos are saved under static/uploads.
- Local demo accounts are not created in production. Production requires SECRET_KEY, ADMIN_EMAIL, and ADMIN_PASSWORD.
- This is a local demonstration prototype. In-app notifications are stored in the database; SMS/WhatsApp push is not configured.
- AI photo matching is an assistive check, not proof of repair. Citizen verification remains the final closure step.
- Do not use the demo with real personal information. Before public production
  use, configure HTTPS, durable storage, backups, access controls, retention,
  and a security/privacy review.

RENDER FREE DEMO DEPLOYMENT
The existing public demo is https://janaseva-demo.onrender.com. It remains
the previously deployed version; local Round 2 changes are not live there
until the verified changes are pushed and redeployed.

1. Push this project to a GitHub repository. The public source repository contains the app code only; .gitignore excludes the local database, uploads, and .env files.
2. In Render, choose New > Blueprint and connect the repository. Render reads render.yaml and creates a free web service.
3. Enter ADMIN_EMAIL and a strong ADMIN_PASSWORD when prompted. SECRET_KEY is generated automatically.
4. After the service deploys, open its Render URL to use the public app. Create citizen accounts through the app; sign in as the configured admin to add workers.

This Blueprint intentionally stores the SQLite database and uploaded photos under /tmp. Render's free service has ephemeral storage and may restart or spin down, so accounts, complaints, and photos can be lost. This is only for a demo: do not enter real personal information or rely on it for records. Durable use requires persistent database and photo storage, plus a security review.

DOCKER WITH PERSISTENT LOCAL VOLUME
1. Copy .env.example to .env and set a unique SECRET_KEY, ADMIN_EMAIL, and
   strong ADMIN_PASSWORD. Do not commit .env.
2. Run: docker compose up --build
3. Visit: http://localhost:5000
4. Stop with Ctrl+C; run docker compose down to stop the container. The named
   civic-fix-data volume keeps SQLite and uploads across container rebuilds.

The Docker volume is local to the host and is not a backup. Back it up and
protect access to it. Do not publish the example credentials or secret key.
