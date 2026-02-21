import threading
import uvicorn
from monitors.system_monitor import monitor_system
from monitors.api_monitor import monitor_api
from monitors.db import init_db

def start_monitors():
    system_thread = threading.Thread(
        target=monitor_system,
        daemon=True
    )

    api_thread = threading.Thread(
        target=monitor_api,
        args=("https://api.github.com",),
        daemon=True
    )

    system_thread.start()
    api_thread.start()

if __name__ == "__main__":
    print("🚀 Starting MyEyeOps (Monitors + API)...")

    # Initialize database
    init_db()

    # Start background monitors
    start_monitors()

    # Start FastAPI server
    uvicorn.run("api.main:app", host="127.0.0.1", port=8000, reload=False)
