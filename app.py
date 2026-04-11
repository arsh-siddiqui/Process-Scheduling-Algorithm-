from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

COLORS = [
    "#FF6B6B", "#4ECDC4", "#FFD93D", "#6BCB77", "#4D96FF",
    "#FF6B9D", "#C77DFF", "#FF9F43", "#48CAE4", "#A8E063"
]

# ── Algorithms ────────────────────────────────────────────────

def fcfs(processes):
    procs = sorted(processes, key=lambda p: p["arrival"])
    t, gantt, rows = 0, [], []
    for p in procs:
        s = max(t, p["arrival"])
        e = s + p["burst"]
        gantt.append({"process": p["name"], "start": s, "end": e})
        ct = e
        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        rows.append({
            "process": p["name"], "arrival": p["arrival"],
            "burst": p["burst"], "completion": ct,
            "turnaround": tat, "waiting": wt
        })
        t = e
    return gantt, rows, []


def sjf(processes):
    procs = [dict(p) for p in processes]
    done, gantt, rows, t = set(), [], [], 0
    while len(done) < len(procs):
        ready = [p for p in procs if p["arrival"] <= t and p["name"] not in done]
        if not ready:
            t += 1
            continue
        c = min(ready, key=lambda x: x["burst"])
        s, e = t, t + c["burst"]
        gantt.append({"process": c["name"], "start": s, "end": e})
        ct = e
        tat = ct - c["arrival"]
        wt = tat - c["burst"]
        rows.append({
            "process": c["name"], "arrival": c["arrival"],
            "burst": c["burst"], "completion": ct,
            "turnaround": tat, "waiting": wt
        })
        done.add(c["name"])
        t = e
    return gantt, rows, []


def rr(processes, quantum):
    procs = sorted(processes, key=lambda p: p["arrival"])
    rem = {p["name"]: p["burst"] for p in procs}
    done, gantt, steps = set(), [], []
    queue, inq, t = [], set(), 0
    for p in procs:
        if p["arrival"] <= t:
            queue.append(p["name"])
            inq.add(p["name"])
    while len(done) < len(procs):
        if not queue:
            t += 1
            for p in procs:
                if p["arrival"] <= t and p["name"] not in inq and p["name"] not in done:
                    queue.append(p["name"])
                    inq.add(p["name"])
            continue
        pid = queue.pop(0)
        ex = min(quantum, rem[pid])
        s, e = t, t + ex
        gantt.append({"process": pid, "start": s, "end": e})
        steps.append({"time": s, "run": pid, "ex": ex, "queue": list(queue)})
        rem[pid] -= ex
        t = e
        for p in procs:
            if p["arrival"] <= t and p["name"] not in inq and p["name"] not in done:
                queue.append(p["name"])
                inq.add(p["name"])
        if rem[pid] > 0:
            queue.append(pid)
        else:
            done.add(pid)
    rows = []
    for p in procs:
        ct = max(g["end"] for g in gantt if g["process"] == p["name"])
        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        rows.append({
            "process": p["name"], "arrival": p["arrival"],
            "burst": p["burst"], "completion": ct,
            "turnaround": tat, "waiting": wt
        })
    return gantt, rows, steps


def compute(processes, algo, quantum=2):
    if algo == "FCFS":
        return fcfs(processes)
    if algo == "SJF":
        return sjf(processes)
    return rr(processes, quantum)


# ── Routes ───────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/simulate", methods=["POST"])
def simulate():
    data = request.get_json()
    algo = data.get("algo", "FCFS")
    quantum = int(data.get("quantum", 2))
    raw = data.get("processes", [])

    processes = []
    for i, p in enumerate(raw):
        try:
            arrival = int(p.get("arrival", 0))
            burst = int(p.get("burst", 0))
        except (ValueError, TypeError):
            return jsonify({"error": f"Invalid values for P{i}"}), 400
        if burst <= 0:
            return jsonify({"error": f"Burst Time for P{i} must be > 0"}), 400
        if arrival < 0:
            return jsonify({"error": f"Arrival Time for P{i} must be ≥ 0"}), 400
        processes.append({"name": f"P{i}", "arrival": arrival, "burst": burst})

    gantt, rows, steps = compute(processes, algo, quantum)

    # Assign colours
    cmap = {p["name"]: COLORS[i % len(COLORS)] for i, p in enumerate(processes)}
    for seg in gantt:
        seg["color"] = cmap[seg["process"]]

    total_t = max(s["end"] for s in gantt)
    avg_wt = round(sum(r["waiting"] for r in rows) / len(rows), 2)
    avg_tat = round(sum(r["turnaround"] for r in rows) / len(rows), 2)

    return jsonify({
        "gantt": gantt,
        "rows": rows,
        "steps": steps,
        "cmap": cmap,
        "total_t": total_t,
        "avg_wt": avg_wt,
        "avg_tat": avg_tat,
        "algo": algo,
        "num_procs": len(processes),
    })


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)