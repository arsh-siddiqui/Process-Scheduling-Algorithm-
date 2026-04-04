import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time

st.set_page_config(
    page_title="CPU Scheduling Visualizer",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800;900&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], section.main, .block-container {
    background: #fafcff !important;
    background-image: 
        radial-gradient(at 0% 0%, hsla(210, 100%, 97%, 1) 0px, transparent 50%),
        radial-gradient(at 100% 0%, hsla(250, 100%, 98%, 1) 0px, transparent 50%) !important;
    font-family: 'Inter', sans-serif !important;
    color: #0f172a !important;
}
[data-testid="stSidebar"] { display: none !important; }
[data-testid="stHeader"]  { background: transparent !important; }

.block-container {
    padding: 2.5rem 2rem 4rem !important;
    max-width: 1060px !important;
    margin: 0 auto !important;
}

.hero {
    background: rgba(255, 255, 255, 0.7);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.8);
    border-radius: 24px;
    padding: 48px 40px;
    margin-bottom: 36px;
    box-shadow: 0 20px 40px -10px rgba(0,0,0,0.05), inset 0 1px 0 rgba(255,255,255,1);
    text-align: center;
}
.hero-title {
    font-family: 'Outfit', sans-serif;
    font-size: clamp(2rem, 5vw, 3.2rem);
    font-weight: 800;
    background: linear-gradient(135deg, #0f172a 0%, #2563eb 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 12px;
    letter-spacing: -1px;
}
.hero-sub {
    font-size: clamp(0.95rem, 2.5vw, 1.1rem);
    color: #64748b;
    margin: 0;
    font-weight: 400;
    line-height: 1.6;
}

.section-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 24px;
    margin-top: 8px;
    display: flex;
    align-items: center;
    gap: 12px;
    letter-spacing: -0.3px;
}
.section-title span.dot {
    width: 6px; height: 20px;
    border-radius: 4px;
    background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
    display: inline-block;
    box-shadow: 0 2px 6px rgba(37,99,235,0.4);
}

.algo-info {
    background: linear-gradient(135deg, #f0f9ff 0%, #f4f4f5 100%);
    border: 1px solid #e2e8f0;
    border-left: 4px solid #0ea5e9;
    border-radius: 12px;
    padding: 16px 20px;
    font-size: 0.95rem;
    color: #334155;
    line-height: 1.6;
    margin-top: 16px;
    margin-bottom: 24px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.02);
}

[data-testid="stDataFrame"], 
[data-testid="stDataEditor"] {
    background-color: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 12px !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.03) !important;
}
[data-testid="stDataFrame"] > div, 
[data-testid="stDataEditor"] > div {
    background-color: #ffffff !important;
}
[data-testid="stDataFrame"] th, 
[data-testid="stDataEditor"] th {
    background-color: #f8fafc !important;
    color: #334155 !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
}
[data-testid="stDataFrame"] td, 
[data-testid="stDataEditor"] td {
    color: #475569 !important;
    font-family: 'Inter', sans-serif !important;
}

.custom-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background-color: #ffffff;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 16px rgba(0,0,0,0.04);
    font-family: 'Inter', sans-serif;
    font-size: 0.95rem;
    margin-top: 10px;
    border: 1px solid #e2e8f0;
}
.custom-table th {
    background-color: #f8fafc;
    color: #0f172a;
    font-weight: 600;
    padding: 14px 20px;
    text-align: left;
    border-bottom: 2px solid #e2e8f0;
}
.custom-table td {
    padding: 14px 20px;
    color: #334155;
    border-bottom: 1px solid #f1f5f9;
    transition: background-color 0.2s ease;
}
.custom-table tr:last-child td {
    border-bottom: none;
}
.custom-table tr:hover td {
    background-color: #f8fafc;
}

.section-card {
    background: rgba(255, 255, 255, 0.85);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 20px;
    padding: 32px 36px;
    margin-bottom: 28px;
    box-shadow: 0 10px 30px -10px rgba(0,0,0,0.04), 0 1px 3px rgba(0,0,0,0.02);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.section-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 15px 35px -10px rgba(0,0,0,0.06), 0 3px 6px rgba(0,0,0,0.02);
}

.metrics-row {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
    margin-top: 8px;
}
.metric-box {
    flex: 1;
    min-width: 140px;
    background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 24px 16px;
    text-align: center;
    box-shadow: 0 4px 6px -1px rgba(0,0,0,0.02), 0 2px 4px -2px rgba(0,0,0,0.02);
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s;
}
.metric-box:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 20px -8px rgba(0,0,0,0.08), 0 4px 6px -2px rgba(0,0,0,0.04);
    border-color: #cbd5e1;
}
.metric-val {
    font-family: 'Outfit', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(135deg, #2563eb 0%, #06b6d4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.1;
    margin-bottom: 8px;
}
.metric-lbl {
    font-size: 0.75rem;
    color: #64748b;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.info-note {
    font-size: 0.85rem;
    color: #64748b;
    margin-top: 10px;
    padding-left: 4px;
    display: block;
    font-weight: 500;
}

.stButton > button {
    border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    border: 1px solid #e2e8f0 !important;
    background: #ffffff !important;
    color: #334155 !important;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: 0 2px 4px rgba(0,0,0,0.02) !important;
    padding: 10px 24px !important;
    height: auto !important;
}
.stButton > button[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(37,99,235,0.2) !important;
}
.stButton > button:hover {
    box-shadow: 0 8px 16px rgba(0,0,0,0.06) !important;
    transform: translateY(-2px) !important;
}
.stButton > button[data-testid="baseButton-primary"]:hover {
    box-shadow: 0 8px 20px rgba(37,99,235,0.3) !important;
    transform: translateY(-2px) scale(1.01) !important;
}

label { font-weight: 600 !important; color: #1e293b !important; font-size: 0.95rem !important; }

@media (max-width: 640px) {
    .section-card  { padding: 20px 20px; }
    .hero          { padding: 32px 24px; }
    .metric-box    { min-width: 120px; padding: 20px 16px; }
    .metric-val    { font-size: 2.2rem; }
}
</style>
""", unsafe_allow_html=True)

PROCESS_COLORS = [
    "#3b82f6", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6",
    "#06b6d4", "#ec4899", "#84cc16", "#f97316", "#14b8a6",
]

ALGO_DESCRIPTIONS = {
    "FCFS — First Come First Serve": (
        "Processes are executed in arrival order. Simple and fair, "
        "but large processes can block shorter ones (convoy effect)."
    ),
    "SJF — Shortest Job First (Non-Preemptive)": (
        "Picks the process with the smallest burst time from the ready queue. "
        "Minimizes average waiting time but may starve long processes."
    ),
    "Round Robin": (
        "Each process gets a fixed time slice (quantum) in cyclic order. "
        "Ensures fairness and good response time. Ideal for time-sharing systems."
    ),
}

if "processes" not in st.session_state:
    st.session_state.processes = pd.DataFrame({
        "Process":      ["P0", "P1", "P2", "P3"],
        "Arrival Time": [0, 2, 4, 6],
        "Burst Time":   [5, 3, 1, 4],
    })
if "quantum" not in st.session_state:
    st.session_state.quantum = 2
if "algo" not in st.session_state:
    st.session_state.algo = "FCFS — First Come First Serve"

def run_fcfs(df: pd.DataFrame):
    procs = df.sort_values("Arrival Time").reset_index(drop=True)
    t, gantt, rows = 0, [], []
    for _, p in procs.iterrows():
        start = max(t, int(p["Arrival Time"]))
        end   = start + int(p["Burst Time"])
        gantt.append({"Process": p["Process"], "Start": start, "End": end})
        rows.append({
            "Process":         p["Process"],
            "Arrival Time":    int(p["Arrival Time"]),
            "Burst Time":      int(p["Burst Time"]),
            "Completion Time": end,
            "Turnaround Time": end - int(p["Arrival Time"]),
            "Waiting Time":    end - int(p["Arrival Time"]) - int(p["Burst Time"]),
        })
        t = end
    return gantt, pd.DataFrame(rows), []

def run_sjf(df: pd.DataFrame):
    procs = df.to_dict("records")
    done, gantt, rows, t = set(), [], [], 0
    while len(done) < len(procs):
        ready = [p for p in procs if int(p["Arrival Time"]) <= t and p["Process"] not in done]
        if not ready:
            t += 1
            continue
        chosen = min(ready, key=lambda x: int(x["Burst Time"]))
        start, end = t, t + int(chosen["Burst Time"])
        gantt.append({"Process": chosen["Process"], "Start": start, "End": end})
        rows.append({
            "Process":         chosen["Process"],
            "Arrival Time":    int(chosen["Arrival Time"]),
            "Burst Time":      int(chosen["Burst Time"]),
            "Completion Time": end,
            "Turnaround Time": end - int(chosen["Arrival Time"]),
            "Waiting Time":    end - int(chosen["Arrival Time"]) - int(chosen["Burst Time"]),
        })
        done.add(chosen["Process"])
        t = end
    return gantt, pd.DataFrame(rows), []

def run_rr(df: pd.DataFrame, quantum: int):
    procs   = df.sort_values("Arrival Time").reset_index(drop=True).to_dict("records")
    rem     = {p["Process"]: int(p["Burst Time"])   for p in procs}
    arrival = {p["Process"]: int(p["Arrival Time"]) for p in procs}
    done, gantt, steps = set(), [], []
    queue, in_q = [], set()
    t = 0

    for p in procs:
        if int(p["Arrival Time"]) <= t:
            queue.append(p["Process"])
            in_q.add(p["Process"])

    while len(done) < len(procs):
        if not queue:
            t += 1
            for p in procs:
                pid = p["Process"]
                if int(p["Arrival Time"]) <= t and pid not in in_q and pid not in done:
                    queue.append(pid)
                    in_q.add(pid)
            continue

        pid    = queue.pop(0)
        exec_t = min(quantum, rem[pid])
        start, end = t, t + exec_t
        gantt.append({"Process": pid, "Start": start, "End": end})
        steps.append({"time": start, "running": pid, "exec_for": exec_t, "queue": list(queue)})
        rem[pid] -= exec_t
        t = end

        for p in procs:
            ppid = p["Process"]
            if int(p["Arrival Time"]) <= t and ppid not in in_q and ppid not in done:
                queue.append(ppid)
                in_q.add(ppid)

        if rem[pid] > 0:
            queue.append(pid)
        else:
            done.add(pid)

    rows = []
    for p in procs:
        ct = max(g["End"] for g in gantt if g["Process"] == p["Process"])
        rows.append({
            "Process":         p["Process"],
            "Arrival Time":    int(p["Arrival Time"]),
            "Burst Time":      int(p["Burst Time"]),
            "Completion Time": ct,
            "Turnaround Time": ct - int(p["Arrival Time"]),
            "Waiting Time":    ct - int(p["Arrival Time"]) - int(p["Burst Time"]),
        })
    return gantt, pd.DataFrame(rows), steps

def compute(df, algo, quantum=2):
    if "FCFS" in algo:
        return run_fcfs(df)
    elif "SJF" in algo:
        return run_sjf(df)
    else:
        return run_rr(df, quantum)

def draw_gantt(gantt: list, df: pd.DataFrame) -> go.Figure:
    processes = df["Process"].tolist()
    color_map = {p: PROCESS_COLORS[i % len(PROCESS_COLORS)] for i, p in enumerate(processes)}
    max_t     = max(s["End"] for s in gantt) + 1

    fig = go.Figure()

    for seg in gantt:
        pid  = seg["Process"]
        dur  = seg["End"] - seg["Start"]
        col  = color_map[pid]
        fig.add_trace(go.Bar(
            name=pid,
            x=[dur],
            y=["Timeline"],
            base=[seg["Start"]],
            orientation="h",
            marker=dict(color=col, opacity=0.9, line=dict(color="#ffffff", width=2)),
            text=pid if dur >= 1 else "",
            textposition="inside",
            insidetextanchor="middle",
            textfont=dict(color="#ffffff", size=14, family="Outfit"),
            hovertemplate=(
                f"<b>{pid}</b><br>"
                f"Start : {seg['Start']}<br>"
                f"End   : {seg['End']}<br>"
                f"Burst : {dur}<extra></extra>"
            ),
            showlegend=False,
        ))

    fig.update_layout(
        barmode="stack",
        paper_bgcolor="#ffffff",
        plot_bgcolor="#f8fafc",
        font=dict(family="Outfit", color="#0f172a", size=12),
        xaxis=dict(
            title="Time (units)",
            gridcolor="#e2e8f0",
            showgrid=True,
            tickmode="linear",
            dtick=1,
            range=[0, max_t],
            title_font=dict(size=12, color="#6b7280"),
            tickfont=dict(size=11, color="#6b7280"),
            zeroline=False,
        ),
        yaxis=dict(showgrid=False, showticklabels=False, fixedrange=True),
        height=110,
        margin=dict(l=10, r=10, t=10, b=44),
        bargap=0,
    )
    return fig

st.markdown("""
<div class="hero">
  <div class="hero-title">CPU Scheduling Visualizer</div>
  <div class="hero-sub">Simulate and analyze CPU scheduling algorithms with a clean dashboard</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title"><span class="dot"></span> Algorithm Selection</div>', unsafe_allow_html=True)

algo = st.selectbox(
    "algorithm",
    list(ALGO_DESCRIPTIONS.keys()),
    index=list(ALGO_DESCRIPTIONS.keys()).index(st.session_state.algo),
    label_visibility="collapsed",
)
st.session_state.algo = algo

if "Round Robin" in algo:
    st.session_state.quantum = st.slider(
        "Time Quantum", min_value=1, max_value=10, value=st.session_state.quantum
    )

st.markdown(f'<div class="algo-info">{ALGO_DESCRIPTIONS[algo]}</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title"><span class="dot"></span> Process Configuration</div>', unsafe_allow_html=True)

ca, cb, cc = st.columns(3)
with ca:
    if st.button("Add Process", use_container_width=True):
        n = len(st.session_state.processes)
        st.session_state.processes = pd.concat([
            st.session_state.processes,
            pd.DataFrame({"Process": [f"P{n}"], "Arrival Time": [0], "Burst Time": [1]})
        ], ignore_index=True)
        st.rerun()
with cb:
    if st.button("Remove Last", use_container_width=True):
        if len(st.session_state.processes) > 1:
            st.session_state.processes = st.session_state.processes.iloc[:-1].reset_index(drop=True)
            st.rerun()
with cc:
    if st.button("Reset", use_container_width=True):
        st.session_state.processes = pd.DataFrame({
            "Process":      ["P0", "P1", "P2", "P3"],
            "Arrival Time": [0, 2, 4, 6],
            "Burst Time":   [5, 3, 1, 4],
        })
        st.rerun()

edited = st.data_editor(
    st.session_state.processes,
    column_config={
        "Process":      st.column_config.TextColumn("Process ID", disabled=True, width="small"),
        "Arrival Time": st.column_config.NumberColumn("Arrival Time", min_value=0, step=1, width="medium"),
        "Burst Time":   st.column_config.NumberColumn("Burst Time",   min_value=1, step=1, width="medium"),
    },
    use_container_width=True,
    hide_index=True,
    num_rows="fixed",
)

valid = True
if edited["Burst Time"].le(0).any():
    st.error("Burst Time must be >= 1 for every process.")
    valid = False
if edited["Arrival Time"].lt(0).any():
    st.error("Arrival Time cannot be negative.")
    valid = False
if valid:
    st.session_state.processes = edited

st.markdown('<span class="info-note" style="margin-bottom: 24px;">Click any cell to edit values directly.</span>', unsafe_allow_html=True)

st.markdown('<div class="section-title"><span class="dot"></span> Simulation Controls</div>', unsafe_allow_html=True)

run = st.button("Run Simulation", type="primary", use_container_width=True)

if run and valid:
    df      = st.session_state.processes.copy()
    quantum = st.session_state.quantum

    with st.spinner("Computing schedule…"):
        time.sleep(0.1)
        gantt, result, steps = compute(df, algo, quantum)

    st.markdown('<br><hr style="border-top: 1px solid #e2e8f0;"><br><div class="section-title"><span class="dot"></span> Gantt Chart Timeline</div>', unsafe_allow_html=True)
    st.plotly_chart(draw_gantt(gantt, df), use_container_width=True, config={"displayModeBar": False})

    avg_wt  = result["Waiting Time"].mean()
    avg_tat = result["Turnaround Time"].mean()
    total_t = max(s["End"] for s in gantt)
    
    html_table_rows = "".join(
        "<tr>" + "".join(f"<td>{val:.0f}</td>" if isinstance(val, (int, float)) else f"<td>{val}</td>" for val in row) + "</tr>" 
        for row in result.values
    )
    html_table_headers = "".join(f"<th>{col}</th>" for col in result.columns)

    combined_results_html = f"""
    <div class="section-card" style="margin-top: 24px;">
        <div class="section-title" style="margin-top: 0;"><span class="dot"></span> Results Table</div>
        <table class="custom-table">
            <thead><tr>{html_table_headers}</tr></thead>
            <tbody>{html_table_rows}</tbody>
        </table>
    </div>
    
    <div class="section-card">
        <div class="section-title" style="margin-top: 0;"><span class="dot"></span> Performance Metrics</div>
        <div class="metrics-row">
            <div class="metric-box">
                <div class="metric-val">{avg_wt:.2f}</div>
                <div class="metric-lbl">Avg Waiting Time</div>
            </div>
            <div class="metric-box">
                <div class="metric-val">{avg_tat:.2f}</div>
                <div class="metric-lbl">Avg Turnaround Time</div>
            </div>
            <div class="metric-box">
                <div class="metric-val">{total_t}</div>
                <div class="metric-lbl">Total Time Units</div>
            </div>
            <div class="metric-box">
                <div class="metric-val">{len(df)}</div>
                <div class="metric-lbl">Total Processes</div>
            </div>
        </div>
    </div>
    """
    
    st.markdown(combined_results_html, unsafe_allow_html=True)

elif run and not valid:
    st.error("Fix validation errors above before running.")

st.markdown("""
<div style='text-align:center;padding:24px 0 12px;font-size:0.85rem;color:#9ca3af;'>
  CPU Scheduling Visualizer
</div>
""", unsafe_allow_html=True)