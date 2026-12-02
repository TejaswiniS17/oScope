
def fcfs(processes):

    processes = sorted(
        processes,
        key=lambda p: p["at"]
    )

    current_time = 0
    results = []

    for p in processes:

        start = max(current_time, p["at"])
        completion = start + p["bt"]

        turnaround = completion - p["at"]
        waiting = turnaround - p["bt"]

        results.append({
            "pid": p["pid"],
            "start": start,
            "completion": completion,
            "waiting": waiting,
            "turnaround": turnaround
        })

        current_time = completion

    return results


def sjf(processes):

    remaining = processes.copy()
    current_time = 0
    results = []

    while remaining:

        available = [
            p for p in remaining
            if p["at"] <= current_time
        ]

        if not available:
            current_time = min(p["at"] for p in remaining)
            continue

        selected = min(
            available,
            key=lambda p: (p["bt"], p["at"], p["pid"])
        )

        start = current_time
        completion = start + selected["bt"]

        turnaround = completion - selected["at"]
        waiting = turnaround - selected["bt"]

        results.append({
            "pid": selected["pid"],
            "start": start,
            "completion": completion,
            "waiting": waiting,
            "turnaround": turnaround
        })

        current_time = completion
        remaining.remove(selected)

    return results


def round_robin(processes, quantum):

    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero")

    queue_processes = sorted(
        processes,
        key=lambda p: (p["at"], p["pid"])
    )

    remaining = {
        p["pid"]: p["bt"] for p in queue_processes
    }

    completion_times = {}
    current_time = 0
    queue = []
    index = 0
    gantt = []

    while index < len(queue_processes) or queue:

        if not queue and index < len(queue_processes):
            current_time = max(
                current_time,
                queue_processes[index]["at"]
            )

        while (
            index < len(queue_processes)
            and queue_processes[index]["at"] <= current_time
        ):
            queue.append(queue_processes[index])
            index += 1

        if not queue:
            continue

        p = queue.pop(0)

        start = current_time
        execution = min(quantum, remaining[p["pid"]])

        current_time += execution
        remaining[p["pid"]] -= execution

        gantt.append({
            "pid": p["pid"],
            "start": start,
            "end": current_time
        })

        while (
            index < len(queue_processes)
            and queue_processes[index]["at"] <= current_time
        ):
            queue.append(queue_processes[index])
            index += 1

        if remaining[p["pid"]] > 0:
            queue.append(p)
        else:
            completion_times[p["pid"]] = current_time

    results = []

    for p in queue_processes:

        turnaround = completion_times[p["pid"]] - p["at"]
        waiting = turnaround - p["bt"]

        results.append({
            "pid": p["pid"],
            "completion": completion_times[p["pid"]],
            "waiting": waiting,
            "turnaround": turnaround
        })

    return {
        "results": results,
        "gantt": gantt
    }
