
def analyze_system(data):

    cpu = data.get("cpu", 0)
    ram = data.get("ram", 0)
    disk = data.get("disk", 0)

    suggestions = []

    # CPU Analysis
    if cpu >= 80:
        suggestions.append(
            "CPU usage is high. Check Task Manager "
            "for applications consuming CPU resources."
        )

    elif cpu >= 50:
        suggestions.append(
            "CPU usage is moderate. Monitor resource usage."
        )

    else:
        suggestions.append(
            "CPU usage is normal."
        )

    # RAM Analysis
    if ram >= 80:
        suggestions.append(
            "RAM usage is high. Close applications "
            "that you are not currently using."
        )

    elif ram >= 60:
        suggestions.append(
            "RAM usage is moderate. Monitor memory consumption."
        )

    else:
        suggestions.append(
            "RAM usage is normal."
        )

    # Disk Analysis
    if disk >= 90:
        suggestions.append(
            "Disk usage is very high. Check storage "
            "and remove unnecessary files safely."
        )

    elif disk >= 75:
        suggestions.append(
            "Disk space is getting limited. "
            "Review your storage."
        )

    else:
        suggestions.append(
            "Disk usage is normal."
        )

    # Overall Health
    if cpu >= 80 or ram >= 80 or disk >= 90:
        health = "Attention Required"

    elif cpu >= 50 or ram >= 60 or disk >= 75:
        health = "Moderate"

    else:
        health = "Healthy"

    return {
        "health": health,
        "suggestions": suggestions
    }
