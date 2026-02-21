from fastapi import FastAPI
import sqlite3
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from prometheus_client import Gauge, Counter, generate_latest
from fastapi.responses import Response


DB_NAME = "myeyeops.db"

app = FastAPI(title="MyEyeOps API")
# === Prometheus Metrics ===
cpu_usage_gauge = Gauge("myeyeops_cpu_usage_percent", "CPU Usage Percentage")
memory_usage_gauge = Gauge("myeyeops_memory_usage_percent", "Memory Usage Percentage")
api_latency_gauge = Gauge("myeyeops_api_latency_seconds", "API Response Latency")
api_status_counter = Counter(
    "myeyeops_api_status_total",
    "API Status Codes",
    ["status"]
)
templates = Jinja2Templates(directory="templates")



def get_connection():
    return sqlite3.connect(DB_NAME)


@app.get("/health")
def health():
    return {"status": "ok", "service": "MyEyeOps"}


@app.get("/incidents")
def get_all_incidents():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, severity, message, status, cpu, memory, created_at, resolved_at
        FROM incidents
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    incidents = []
    for row in rows:
        incidents.append({
            "id": row[0],
            "severity": row[1],
            "message": row[2],
            "status": row[3],
            "cpu": row[4],
            "memory": row[5],
            "created_at": row[6],
            "resolved_at": row[7],
        })

    return incidents
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, severity, message, status, cpu, memory, created_at, resolved_at
        FROM incidents
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    incidents = []
    for row in rows:
        incidents.append({
            "id": row[0],
            "severity": row[1],
            "message": row[2],
            "status": row[3],
            "cpu": row[4],
            "memory": row[5],
            "created_at": row[6],
            "resolved_at": row[7],
        })

    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "incidents": incidents}
    )
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

