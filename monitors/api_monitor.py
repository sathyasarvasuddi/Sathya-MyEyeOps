import requests
import time
from datetime import datetime


def monitor_api(url, interval=10, timeout=5):
    print(f"🌐 MyOpsEye API monitor started for: {url}")

    try:
        while True:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            try:
                response = requests.get(url, timeout=timeout)
                status = response.status_code
                latency = response.elapsed.total_seconds()

                print(
                    f"[{timestamp}] API {url} | "
                    f"Status: {status} | Latency: {latency}s"
                )

            except requests.exceptions.RequestException as e:
                print(f"[{timestamp}] API {url} | ERROR: {e}")

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\n🛑 MyOpsEye API monitor stopped.")
