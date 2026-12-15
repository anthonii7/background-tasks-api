# Background Tasks

Module 5 exercise: endpoints that respond right away and do the slow work afterwards with FastAPI's `BackgroundTasks`.

```
background-tasks-api/
├── app/
│   ├── main.py              ← includes the router at /reports
│   └── routers/
│       └── reports.py       ← generate_report, send_notification + the 4 endpoints
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

| Method | Path | Does |
|---|---|---|
| POST | `/reports/` | Starts a report in the background, returns its `report_id` right away |
| GET | `/reports/{report_id}` | `pending` → `processing` → `complete` (with the result), or 404 |
| POST | `/reports/notifications` | Queues a notification, returns right away |
| GET | `/reports/notifications/log` | Notifications that have been sent so far |

`report_type`, `rows`, `recipient`, and `message` are query parameters.

## What to look for

- POST `/reports/` comes back instantly even though the report takes 2 seconds
- GET the report right after: `processing`. A couple seconds later: `complete`
- After POST `/reports/notifications`, the log is empty for about a second, then shows the message
