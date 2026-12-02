
from flask import Flask, jsonify
from modules.monitor import get_system_info
from modules.process import get_processes
from modules.alerts import check_alerts
from modules.ai_assistant import analyze_system
from flask import Flask, jsonify, request, render_template_string
from modules.scheduler import fcfs, sjf, round_robin

app = Flask(__name__)


@app.route("/")
def home():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>oScope Dashboard</title>

        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>

            body {
                background: #101827;
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 25px;
            }

            h1 {
                color: #38bdf8;
                font-size: 38px;
            }

            .container {
                max-width: 1100px;
                margin: auto;
            }

            .cards {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 20px;
                margin: 30px 0;
            }

            .card {
                background: #1e293b;
                padding: 25px;
                width: 250px;
                border-radius: 12px;
            }

            .value {
                color: #38bdf8;
                font-size: 36px;
            }

            .section {
                background: #1e293b;
                padding: 25px;
                margin: 30px auto;
                border-radius: 12px;
            }

            input {
                padding: 12px;
                width: 70%;
                max-width: 400px;
                border-radius: 8px;
                border: none;
                margin: 15px;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
            }

            th, td {
                padding: 12px;
                border-bottom: 1px solid #475569;
            }

            th {
                background: #2563eb;
            }

            .warning {
                color: #facc15;
                background: #422006;
                padding: 12px;
                margin: 10px;
                border-radius: 8px;
            }

            .success {
                color: #4ade80;
                background: #14532d;
                padding: 12px;
                margin: 10px;
                border-radius: 8px;
            }

            .ai-result {
                background: #0f172a;
                padding: 18px;
                margin-top: 20px;
                border-radius: 10px;
                text-align: left;
                line-height: 1.7;
            }

            button {
                background: #2563eb;
                color: white;
                border: none;
                padding: 12px 20px;
                border-radius: 7px;
                cursor: pointer;
                margin: 8px;
            }

            button:hover {
                background: #1d4ed8;
            }

            .status {
                color: #94a3b8;
                margin: 20px;
            }

        </style>
    </head>

    <body>

    <div class="container">

        <h1>oScope</h1>
        <h3>AI-Assisted Operating System Monitoring System</h3>

        <!-- RESOURCE MONITORING -->

        <div class="cards">

            <div class="card">
                <h2>CPU Usage</h2>
                <div class="value" id="cpu">Loading...</div>
            </div>

            <div class="card">
                <h2>RAM Usage</h2>
                <div class="value" id="ram">Loading...</div>
            </div>

            <div class="card">
                <h2>Disk Usage</h2>
                <div class="value" id="disk">Loading...</div>
            </div>

        </div>


        <!-- SYSTEM ALERTS -->

        <div class="section">

            <h2>System Health Alerts</h2>

            <div id="alerts">
                Checking system health...
            </div>

        </div>


        <!-- AI ASSISTANT -->

        <div class="section">

            <h2>AI System Assistant</h2>

            <p>
                Analyse your system performance
                and get intelligent recommendations.
            </p>

            <button onclick="runAssistant()">
                Analyse My System
            </button>

            <div id="aiResult" class="ai-result">
                Click the button to analyse your system.
            </div>

        </div>


        <!-- PROCESS MONITORING -->

        <div class="section">

            <h2>Running Processes</h2>

            <input
                type="text"
                id="search"
                placeholder="Search process by name..."
            >

            <button onclick="sortProcesses()">
                Sort by Memory
            </button>

            <table>

                <thead>
                    <tr>
                        <th>Process ID</th>
                        <th>Process Name</th>
                        <th>Memory Usage (%)</th>
                    </tr>
                </thead>

                <tbody id="processTable">
                    <tr>
                        <td colspan="3">Loading processes...</td>
                    </tr>
                </tbody>

            </table>

        </div>

        <p class="status" id="status">
            Connecting to system...
        </p>

    </div>


    <script>

        let allProcesses = [];
        let descending = true;


        // SYSTEM MONITORING

        async function updateSystem() {

            try {

                const response = await fetch('/api/system');
                const data = await response.json();

                document.getElementById('cpu').innerText =
                    data.cpu + '%';

                document.getElementById('ram').innerText =
                    data.ram + '%';

                document.getElementById('disk').innerText =
                    data.disk + '%';

                document.getElementById('status').innerText =
                    'System monitoring active';

            }
            catch(error) {

                console.log(error);

            }

        }


        // SYSTEM ALERTS

        async function updateAlerts() {

            try {

                const response = await fetch('/api/alerts');
                const alerts = await response.json();

                const box = document.getElementById('alerts');

                box.innerHTML = '';

                alerts.forEach(alert => {

                    const message = document.createElement('div');

                    message.className =
                        alert.type === 'warning'
                        ? 'warning'
                        : 'success';

                    message.textContent = alert.message;

                    box.appendChild(message);

                });

            }
            catch(error) {

                console.log(error);

            }

        }


        // AI SYSTEM ASSISTANT

        async function runAssistant() {

            const box = document.getElementById('aiResult');

            box.innerHTML = 'Analysing system resources...';

            try {

                const response = await fetch('/api/assistant');

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.error || 'Analysis failed');
                }

                box.innerHTML = '';

                const heading = document.createElement('h3');

                heading.textContent =
                    'System Health: ' + data.health;

                box.appendChild(heading);

                const title = document.createElement('h4');

                title.textContent = 'AI Recommendations';

                box.appendChild(title);

                data.suggestions.forEach(item => {

                    const p = document.createElement('p');

                    p.textContent = '• ' + item;

                    box.appendChild(p);

                });

            }
            catch(error) {

                box.textContent =
                    'Unable to analyse system. Please try again.';

                console.log(error);

            }

        }


        // PROCESS MONITORING

        async function updateProcesses() {

            try {

                const response = await fetch('/api/processes');

                allProcesses = await response.json();

                displayProcesses();

            }
            catch(error) {

                console.log(error);

            }

        }


        // DISPLAY PROCESSES

        function displayProcesses() {

            const search = document
                .getElementById('search')
                .value.toLowerCase();

            let filtered = allProcesses.filter(p =>
                (p.name || '').toLowerCase().includes(search)
            );

            filtered.sort((a, b) =>
                descending
                ? b.memory - a.memory
                : a.memory - b.memory
            );

            const table =
                document.getElementById('processTable');

            table.innerHTML = '';

            filtered.forEach(p => {

                const row = document.createElement('tr');

                [p.pid, p.name, p.memory + '%'].forEach(value => {

                    const cell = document.createElement('td');

                    cell.textContent = value;

                    row.appendChild(cell);

                });

                table.appendChild(row);

            });

            if (filtered.length === 0) {

                table.innerHTML =
                    '<tr><td colspan="3">No processes found</td></tr>';

            }

        }


        // SEARCH

        document.getElementById('search')
            .addEventListener('input', displayProcesses);


        // SORT

        function sortProcesses() {

            descending = !descending;

            displayProcesses();

        }


        // AUTOMATIC REFRESH

        updateSystem();
        updateAlerts();
        updateProcesses();

        setInterval(updateSystem, 3000);
        setInterval(updateAlerts, 5000);
        setInterval(updateProcesses, 5000);

    </script>

    </body>
    </html>
    """


# SYSTEM API

@app.route("/api/system")
def system():

    try:
        return jsonify(get_system_info())

    except Exception:
        app.logger.exception("System API error")
        return jsonify({"error": "System monitoring failed"}), 500


# PROCESS API

@app.route("/api/processes")
def processes():

    try:
        return jsonify(get_processes())

    except Exception:
        app.logger.exception("Process API error")
        return jsonify({"error": "Process monitoring failed"}), 500


# ALERT API

@app.route("/api/alerts")
def alerts():

    try:
        data = get_system_info()
        return jsonify(check_alerts(data))

    except Exception:
        app.logger.exception("Alert API error")
        return jsonify({"error": "Alert checking failed"}), 500


# AI ASSISTANT API

@app.route("/api/assistant")
def assistant():

    try:
        data = get_system_info()
        result = analyze_system(data)

        return jsonify(result)

    except Exception:
        app.logger.exception("AI assistant error")
        return jsonify({"error": "System analysis failed"}), 500
@app.route("/scheduler")
def scheduler_page():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <title>oScope - CPU Scheduler</title>
    <style>
        body {
            background: #101827;
            color: white;
            font-family: Arial;
            padding: 25px;
        }

        h1 { color: #38bdf8; }

        input, select, button {
            padding: 10px;
            margin: 6px;
            border-radius: 6px;
            border: none;
        }

        button {
            background: #0284c7;
            color: white;
            cursor: pointer;
        }

        table {
            width: 100%;
            margin-top: 20px;
            border-collapse: collapse;
        }

        th, td {
            padding: 12px;
            border: 1px solid #475569;
            text-align: center;
        }

        th { background: #1e3a5f; }

        .card {
            background: #1e293b;
            padding: 18px;
            margin-top: 20px;
            border-radius: 10px;
        }

        .gantt {
            display: flex;
            overflow-x: auto;
            margin-top: 15px;
        }

        .block {
            background: #0284c7;
            border: 2px solid #101827;
            padding: 15px 10px;
            min-width: 45px;
            text-align: center;
        }

        #message { color: #fca5a5; }
    </style>
</head>

<body>

    <h1>oScope - CPU Scheduling Simulator</h1>
    <p>Simulate FCFS, SJF and Round Robin scheduling algorithms.</p>

    <div class="card">
        <h3>Process Details</h3>

        <table>
            <thead>
                <tr>
                    <th>Process</th>
                    <th>Arrival Time</th>
                    <th>Burst Time</th>
                </tr>
            </thead>
            <tbody id="processRows"></tbody>
        </table>

        <button onclick="addProcess()">+ Add Process</button>
        <button onclick="removeProcess()">Remove Last</button>
    </div>

    <div class="card">
        <h3>Scheduling Algorithm</h3>

        <select id="algorithm">
            <option value="fcfs">FCFS</option>
            <option value="sjf">SJF (Non-preemptive)</option>
            <option value="rr">Round Robin</option>
        </select>

        <label>Time Quantum:</label>
        <input type="number" id="quantum" value="2" min="1">

        <button onclick="runScheduler()">Run Simulation</button>
        <p id="message"></p>
    </div>

    <div class="card" id="output" style="display:none">
        <h3>Simulation Results</h3>

        <p id="algorithmResult"></p>
        <p id="waiting"></p>
        <p id="turnaround"></p>

        <h3>Gantt Chart</h3>
        <div class="gantt" id="gantt"></div>

        <h3>Process Results</h3>
        <table>
            <thead>
                <tr>
                    <th>Process</th>
                    <th>Completion Time</th>
                    <th>Waiting Time</th>
                    <th>Turnaround Time</th>
                </tr>
            </thead>
            <tbody id="results"></tbody>
        </table>
    </div>

<script>
    let count = 0;

    function addProcess() {
        count++;

        const row = document.createElement("tr");
        row.innerHTML = `
            <td>P${count}</td>
            <td><input type="number" class="arrival" value="0" min="0"></td>
            <td><input type="number" class="burst" value="5" min="1"></td>
        `;

        document.getElementById("processRows").appendChild(row);
    }

    function removeProcess() {
        const rows = document.getElementById("processRows");
        if (rows.rows.length > 1) {
            rows.deleteRow(rows.rows.length - 1);
            count--;
        }
    }

    for (let i = 0; i < 3; i++) {
        addProcess();
    }

    async function runScheduler() {
        const rows = document.querySelectorAll("#processRows tr");
        const processes = [];

        for (let i = 0; i < rows.length; i++) {
            const arrival = Number(rows[i].querySelector(".arrival").value);
            const burst = Number(rows[i].querySelector(".burst").value);

            if (!Number.isInteger(arrival) ||
                !Number.isInteger(burst) ||
                arrival < 0 || burst <= 0) {
                document.getElementById("message").textContent =
                    "Enter valid non-negative arrival times and positive burst times.";
                return;
            }

            processes.push({
                pid: rows[i].cells[0].textContent,
                at: arrival,
                bt: burst
            });
        }

        const algorithm = document.getElementById("algorithm").value;
        const quantum = Number(document.getElementById("quantum").value);

        if (algorithm === "rr" &&
            (!Number.isInteger(quantum) || quantum <= 0)) {
            document.getElementById("message").textContent =
                "Enter a positive integer time quantum.";
            return;
        }

        document.getElementById("message").textContent = "Running...";

        try {
            const response = await fetch("/api/schedule", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({
                    processes: processes,
                    algorithm: algorithm,
                    quantum: quantum
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Scheduling failed");
            }

            document.getElementById("message").textContent = "";
            document.getElementById("output").style.display = "block";

            document.getElementById("algorithmResult").textContent =
                "Algorithm: " + data.algorithm;

            document.getElementById("waiting").textContent =
                "Average Waiting Time: " + data.average_waiting_time;

            document.getElementById("turnaround").textContent =
                "Average Turnaround Time: " + data.average_turnaround_time;

            const resultBody = document.getElementById("results");
            resultBody.innerHTML = "";

            data.results.forEach(p => {
                const row = document.createElement("tr");

                [p.pid, p.completion, p.waiting, p.turnaround]
                    .forEach(value => {
                        const cell = document.createElement("td");
                        cell.textContent = value;
                        row.appendChild(cell);
                    });

                resultBody.appendChild(row);
            });

            const gantt = document.getElementById("gantt");
            gantt.innerHTML = "";

            data.gantt.forEach(block => {
                const item = document.createElement("div");
                item.className = "block";
                item.style.minWidth =
                    Math.max(45, (block.end - block.start) * 35) + "px";

                item.textContent =
                    block.pid + "\\n" + block.start + "-" + block.end;

                gantt.appendChild(item);
            });

        } catch (error) {
            document.getElementById("message").textContent = error.message;
        }
    }
</script>

</body>
</html>
""")

@app.route("/api/schedule", methods=["POST"])
def run_scheduler():
    try:
        data = request.get_json()

        processes = data.get("processes", [])
        algorithm = data.get("algorithm", "fcfs").lower()
        quantum = int(data.get("quantum", 2))

        if not processes:
            return jsonify({"error": "Enter at least one process"}), 400

        for p in processes:
            p["at"] = int(p["at"])
            p["bt"] = int(p["bt"])

            if p["at"] < 0 or p["bt"] <= 0:
                return jsonify({
                    "error": "Arrival time must be non-negative and burst time must be positive"
                }), 400

        if algorithm == "fcfs":
            results = fcfs(processes)
            gantt = [
                {
                    "pid": p["pid"],
                    "start": p["start"],
                    "end": p["completion"]
                }
                for p in results
            ]

        elif algorithm == "sjf":
            results = sjf(processes)
            gantt = [
                {
                    "pid": p["pid"],
                    "start": p["start"],
                    "end": p["completion"]
                }
                for p in results
            ]

        elif algorithm == "rr":
            if quantum <= 0:
                return jsonify({"error": "Quantum must be positive"}), 400

            output = round_robin(processes, quantum)
            results = output["results"]
            gantt = output["gantt"]

        else:
            return jsonify({"error": "Invalid scheduling algorithm"}), 400

        avg_waiting = sum(
            p["waiting"] for p in results
        ) / len(results)

        avg_turnaround = sum(
            p["turnaround"] for p in results
        ) / len(results)

        return jsonify({
            "algorithm": algorithm.upper(),
            "results": results,
            "gantt": gantt,
            "average_waiting_time": round(avg_waiting, 2),
            "average_turnaround_time": round(avg_turnaround, 2)
        })

    except (ValueError, TypeError, KeyError, AttributeError):
        return jsonify({"error": "Invalid process data. Check your inputs."}), 400
# START FLASK SERVER
if __name__ == "__main__":
    app.run(debug=True)