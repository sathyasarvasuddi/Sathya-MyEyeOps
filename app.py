import threading
import time
from monitors.system_monitor import monitor_system
from monitors.api_monitor import monitor_api
from monitors.db import init_db

def main():
    print("🚀 MyEyeOps starting all monitors...")

    # Initialize database once
    init_db()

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

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 MyEyeOps stopped.")

if __name__ == "__main__":
    main()
