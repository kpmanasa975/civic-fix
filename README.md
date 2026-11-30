# Civic Fix

Civic Fix is an existing Flask and SQLite civic-complaint prototype, upgraded
with a browser-based voice assistant, citizen/worker/admin workspaces, an
official community feed, and a dedicated notification centre. It is not
connected to a government department or emergency service.

## Run locally (Windows)

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000>. The local development app creates its SQLite
database and sample staff accounts on first start. Sample accounts are for
local demonstration only; use the existing `README.txt` for those credentials.
Production mode does not create demo accounts.

## Run with Docker Compose

1. Copy `.env.example` to `.env`.
2. Replace `SECRET_KEY`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD` with unique values.
3. Run `docker compose up --build`.
4. Open <http://localhost:5000>. Set `CIVIC_FIX_PORT` to choose another host port.
5. Stop with Ctrl+C; `docker compose down` stops the container without removing
   the named `civic-fix-data` volume.

The container stores SQLite and uploads in `/data`, backed by that named
volume. Back up the volume separately; it is not itself a backup. The optional
`OPENAI_API_KEY` is not needed to start or use the app. Do not commit `.env`.

Docker was unavailable in the implementation environment, so the image build,
Compose startup, health check, and persistent-volume behavior have not been
executed here.

## Voice and accessibility

- The dedicated voice assistant guides complaint creation, tracking, review,
  and submission; a visible global Voice help control supports navigation,
  department lookup, account-field dictation, complaint status, and spoken
  notification summaries throughout the app.
- Browser speech recognition and speech playback are provided by the browser
  and device, using `en-IN`, `hi-IN`, or `kn-IN` when available. They may not be
  installed or accurate on every device. Mixed-language recognition depends on
  the browser provider and is not guaranteed.
- The app displays live transcripts and errors, supports repeat/edit/manual
  entry, and requires review and confirmation before a voice complaint is
  submitted. It never uses voice to capture a password.
- If recognition is unavailable or microphone permission is denied, use the
  text controls. Recognition can require a secure browser context; localhost is
  treated as secure by modern browsers.

## Workspaces and data

- Citizens see only their own complaint records, can update their profile,
  submit/track reports, and review worker resolution evidence.
- Workers see assigned reports, submit work status and before/after evidence,
  and publish official community updates.
- Administrators manage complaints, staff, citizen account access, complaint
  categories and routing, community-post moderation, and aggregate CSV reports.
- Administrators can send user-scoped announcements to active citizens, workers,
  or both; citizens can filter community activity by district, taluk, and village.
- Community posts, likes, and comments are stored separately from complaints.
  Authenticated community members can view and react; only workers and admins
  can publish official posts.
- Notifications are user-scoped, categorized, and stored in SQLite. They can
  be marked read individually or all at once.
- Complaint submission uses an idempotency token. Offline drafts and eligible
  queued reports are stored in that browser's IndexedDB and synchronize after
  the citizen is online and signed in. A local draft is not a server-confirmed
  complaint.
- Startup performs additive SQLite schema updates. Existing complaint and user
  rows are retained. Before deploying against any production database, take
  and verify a restorable backup first; this prototype has not been certified
  for production data.

## Test

```powershell
python -m unittest discover -s tests -v
```

The tests use a temporary SQLite database and upload directory; they do not
modify the checked-in demo database or stored photos.

## Deployment and limitations

The existing Render configuration remains separate from this local upgrade;
this work does not change or redeploy the public service. The free Render
configuration uses ephemeral storage and is demo-only. Real deployment
requires HTTPS, durable database and media storage, backups, retention and
access-control policies, official and accurate location directories, and a
security/privacy review. Do not enter real personal information or rely on
this prototype for urgent or official records.
