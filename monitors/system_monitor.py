import psutil
import time
import logging
import uuid
from datetime import datetime
from api.main import cpu_usage_gauge, memory_usage_gauge

# -----------------------------
# Thresholds
# -----------------------------
CPU_WARNING_THRESHOLD = 80
CPU_CRITICAL_THRESHOLD = 90
MEMORY_WARNING_THRESHOLD = 75
MEMORY_CRITICAL_THRESHOLD = 85

# -----------------------------
# Incident states
# -----------------------------
INCIDENT_OPEN = "OPEN"
INCIDENT_RESOLVED = "RESOLVED"

current_incident = None  # Tracks active incident

# -----------------------------
# Logging config
# -----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# -----------------------------
# Health evaluation
# -----------------------------
def evaluate_system_health(cpu, memory):
    if cpu >= CPU_CRITICAL_THRESHOLD:
        return "CRITICAL", f"CPU usage critical: {cpu}%"

    if memory >= MEMORY_CRITICAL_THRESHOLD:
        return "CRITICAL", f"Memory usage critical: {memory}%"

    if cpu >= CPU_WARNING_THRESHOLD:
        return "WARNING", f"CPU usage high: {cpu}%"

    if memory >= MEMORY_WARNING_THRESHOLD:
        return "WARNING", f"Memory usage high: {memory}%"

    return "INFO", "System operating normally"

# -----------------------------
# Incident management
# -----------------------------
def manage_incident(severity, message, cpu, memory):
    global current_incident

    if severity in ["WARNING", "CRITICAL"]:
        if current_incident is None:
            current_incident = {
                "id": f"INC-{uuid.uuid4().hex[:6]}",
                "severity": severity,
                "message": message,
                "status": INCIDENT_OPEN,
                "cpu": cpu,
                "memory": memory,
                "created_at": datetime.now()
            }

            logging.error(
                f"🚨 Incident CREATED | {current_incident['id']} | "
                f"{severity} | {message}"
            )
        else:
            logging.info(
                f"Incident {current_incident['id']} still OPEN | "
                f"CPU: {cpu}% | Memory: {memory}%"
            )

    else:
        if current_incident:
            logging.info(
                f"✅ Incident RESOLVED | {current_incident['id']}"
            )
            current_incident = None

# -----------------------------
# System monitor
# -----------------------------
def monitor_system(interval=5):
    logging.info("👁️ MyEyeOps system monitor started")

    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory().percent

    # ✅ ADD THESE TWO LINES HERE
            cpu_usage_gauge.set(cpu)
            memory_usage_gauge.set(memory)

            severity, message = evaluate_system_health(cpu, memory)
            manage_incident(severity, message, cpu, memory)

            time.sleep(interval)

    except KeyboardInterrupt:
        logging.warning("🛑 MyEyeOps system monitor stopped")

# -----------------------------
# Entry point
# -----------------------------
if __name__ == "__main__":
    monitor_system()
