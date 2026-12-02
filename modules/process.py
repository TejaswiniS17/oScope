import psutil

def get_processes():
    processes = []

    for p in psutil.process_iter(
        ['pid', 'name', 'memory_percent']
    ):
        try:
            processes.append({
                'pid': p.info['pid'],
                'name': p.info['name'],
                'memory': round(
                    p.info['memory_percent'] or 0, 2
                )
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied):
            continue

    return processes