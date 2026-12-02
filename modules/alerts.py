
def check_alerts(data):

    alerts = []

    cpu = data.get("cpu", 0)
    ram = data.get("ram", 0)
    disk = data.get("disk", 0)

    # CPU alert
    if cpu >= 80:
        alerts.append({
            "type": "warning",
            "message": "High CPU usage detected!"
        })

    # RAM alert
    if ram >= 80:
        alerts.append({
            "type": "warning",
            "message": "High RAM usage detected!"
        })

    # Disk alert
    if disk >= 90:
        alerts.append({
            "type": "warning",
            "message": "Low disk space! Disk usage is high."
        })

    # Normal status
    if not alerts:
        alerts.append({
            "type": "success",
            "message": "All system resources are operating normally."
        })

    return alerts
