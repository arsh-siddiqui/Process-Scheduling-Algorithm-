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
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .block-container {
    background-color: #ffffff !important;
    font-family: 'Inter', sans-serif !important;
    color: #555555 !important;
}

[data-testid="stSidebar"] { display: none !important; }
[data-testid="stHeader"] { background: transparent !important; }
.stDeployButton { display: none !important; }

.block-container {
    padding: 2rem 2rem 4rem !important;
    max-width: 1000px !important;
}

/* CARDS */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px !important;
    border: none !important;
    background: #ffffff !important;
    box-shadow: 0 4px 15px rgba(0,0,0,0.03) !important;
    margin-bottom: 24px !important;
}
[data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 24px !important;
}

/* HERO SECTION */
.hero {
    background: linear-gradient(135deg, #4FC3F7 0%, #9575CD 100%);
    border-radius: 12px;
    padding: 40px 32px;
    text-align: center;
    color: #ffffff;
    box-shadow: 0 8px 24px rgba(79, 195, 247, 0.2);
    margin-bottom: 32px;
}
.hero h1 {
    font-family: 'Outfit', sans-serif;
    font-weight: 700;
    font-size: 2.6rem;
    margin: 0;
    color: #ffffff !important;
}
.hero p {
    font-size: 1.1rem;
    color: #ffffff !important;
    opacity: 0.95;
    margin-top: 8px;
    font-weight: 500;
}

/* HEADINGS inside cards */
h3 {
    font-family: 'Outfit', sans-serif !important;
    color: #4FC3F7 !important;
    font-weight: 700 !important;
    font-size: 1.4rem !important;
    margin-bottom: 20px !important;
}
p, span, div, label {
    color: #555555 !important;
}

/* BUTTONS */
.stButton > button {
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: all 0.2s ease !important;
    border: none !important;
}
/* Primary Button (Run) */
.stButton > button[data-testid="baseButton-primary"] {
    background: #4DB6AC !important;
    color: #ffffff !important;
    box-shadow: 0 4px 12px rgba(77, 182, 172, 0.3) !important;
    padding: 10px 24px !important;
}
.stButton > button[data-testid="baseButton-primary"]:hover {
    background: #26A69A !important;
    transform: translateY(-1px) !important;
}
/* Secondary Buttons */
.stButton > button[data-testid="baseButton-secondary"] {
    background: #E1F5FE !important;
    color: #2196F3 !important;
    box-shadow: 0 2px 6px rgba(0,0,0,0.02) !important;
}
.stButton > button[data-testid="baseButton-secondary"]:hover {
    background: #B3E5FC !important;
    transform: translateY(-1px) !important;
}

/* DATA EDITOR & TABLE */
[data-testid="stDataFrame"], [data-testid="stDataEditor"] {
    border-radius: 8px !important;
    border: 1px solid #EEEEEE !important;
    background: #ffffff !important;
    overflow: hidden !important;
}
[data-testid="stDataFrame"] > div, [data-testid="stDataEditor"] > div {
    background: #ffffff !important;
}
[data-testid="stDataFrame"] th, [data-testid="stDataEditor"] th {
    background: #E3F2FD !important;
    color: #444444 !important;
    font-weight: 600 !important;
    border-bottom: 2px solid #EEEEEE !important;
}
[data-testid="stDataFrame"] td, [data-testid="stDataEditor"] td {
    background: #ffffff !important;
    color: #555555 !important;
    border-bottom: 1px solid #F9F9F9 !important;
}

/* Custom Output Table wrapper for strict colors if Streamlit overrides */
table.dataframe {
    width: 100%;
    border-collapse: collapse;
    background: #ffffff;
    border-radius: 8px;
    overflow: hidden;
}
table.dataframe th {
    background: #E3F2FD !important;
    color: #444444 !important;
    text-align: left;
    padding: 10px;
    font-weight: 600;
    border: 1px solid #EEEEEE;
}
table.dataframe td {
    background: #ffffff !important;
    color: #555555 !important;
    padding: 10px;
    border: 1px solid #EEEEEE;
}

/* METRICS HTML */
.metrics-container {
    display: flex;
    gap: 16px;
    flex-wrap: wrap;
    margin-top: 10px;
}
.metric-card {
    flex: 1;
    background: #E0F7FA;
    border-radius: 12px;
    padding: 20px 16px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.02);
    min-width: 140px;
}
.metric-card.purple {
    background: #EDE7F6;
}
.metric-value {
    font-family: 'Outfit', sans-serif;
    font-size: 2.4rem;
    font-weight: 800;
    color: #4DB6AC;
    margin-bottom: 4px;
}
.metric-card.purple .metric-value {
    color: #9575CD;
}
.metric-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #555555;
    text-transform: uppercase;
    letter-spacing: 1px;
}
</style>
""", unsafe_allow_html=True)

PROCESS_COLORS = [
    "#4FC3F7", "#4DB6AC", "#9575CD", "#64B5F6", "#81C784", "#BA68C8", "#4DD0E1", "#81D4FA", "#A1887F", "#F06292"
]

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
    done, gantt = set(), []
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
    return gantt, pd.DataFrame(rows), []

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
    max_t     = max(s["End"] for s in gantt) + 1 if len(gantt) > 0 else 10

    fig = go.Figure()

    for seg in gantt:
        pid  = seg["Process"]
        dur  = seg["End"] - seg["Start"]
        col  = color_map.get(pid, "#4FC3F7")
        fig.add_trace(go.Bar(
            name=pid,
            x=[dur],
            y=[""],
            base=[seg["Start"]],
            orientation="h",
            marker=dict(color=col, line=dict(color="#ffffff", width=2)),
            text=pid if dur >= 0.5 else "",
            textposition="inside",
            insidetextanchor="middle",
            textfont=dict(color="#ffffff", size=14, family="Outfit", weight="bold"),
            hovertemplate=(
                f"<b><span style='color:#ffffff'>{pid}</span></b><br>"
                f"<span style='color:#ffffff'>Start : {seg['Start']}</span><br>"
                f"<span style='color:#ffffff'>End   : {seg['End']}</span><br>"
                f"<span style='color:#ffffff'>Burst : {dur}</span><extra></extra>"
            ),
            showlegend=False,
        ))

    fig.update_layout(
        barmode="stack",
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font=dict(family="Inter", color="#555555", size=13),
        xaxis=dict(
            title="Timeline (Units)",
            gridcolor="#EEEEEE",
            showgrid=True,
            tickmode="linear",
            dtick=1,
            range=[0, max_t],
            title_font=dict(size=13, color="#555555", family="Outfit"),
            tickfont=dict(size=12, color="#555555"),
            zeroline=False,
        ),
        yaxis=dict(showgrid=False, showticklabels=False, fixedrange=True),
        height=130,
        margin=dict(l=10, r=10, t=10, b=40),
        bargap=0.3,
        hoverlabel=dict(bgcolor="#9575CD", font_size=13)
    )
    return fig

# ─────────────────────────────────────────────
# LAYOUT RENDERING
# ─────────────────────────────────────────────

st.markdown("""
<div class="hero">
  <h1>⚙️ CPU Scheduling Visualizer</h1>
  <p>Interactive simulation with real-time Gantt chart</p>
</div>
""", unsafe_allow_html=True)

with st.container(border=True):
    st.markdown("<h3>Algorithm Selection</h3>", unsafe_allow_html=True)
    algo = st.selectbox(
        "Choose an Algorithm",
        ["FCFS — First Come First Serve", "SJF — Shortest Job First (Non-Preemptive)", "Round Robin"],
        index=["FCFS — First Come First Serve", "SJF — Shortest Job First (Non-Preemptive)", "Round Robin"].index(st.session_state.algo),
        label_visibility="collapsed"
    )
    st.session_state.algo = algo

    if "Round Robin" in algo:
        st.session_state.quantum = st.slider("Time Quantum", min_value=1, max_value=10, value=st.session_state.quantum)


with st.container(border=True):
    st.markdown("<h3>Input Table</h3>", unsafe_allow_html=True)
    
    ca, cb, cc = st.columns(3)
    with ca:
        if st.button("➕ Add Process", use_container_width=True):
            n = len(st.session_state.processes)
            st.session_state.processes = pd.concat([
                st.session_state.processes,
                pd.DataFrame({"Process": [f"P{n}"], "Arrival Time": [0], "Burst Time": [1]})
            ], ignore_index=True)
            st.rerun()
    with cb:
        if st.button("➖ Remove Last", use_container_width=True):
            if len(st.session_state.processes) > 1:
                st.session_state.processes = st.session_state.processes.iloc[:-1].reset_index(drop=True)
                st.rerun()
    with cc:
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.processes = pd.DataFrame({
                "Process":      ["P0", "P1", "P2", "P3"],
                "Arrival Time": [0, 2, 4, 6],
                "Burst Time":   [5, 3, 1, 4],
            })
            st.rerun()

    edited = st.data_editor(
        st.session_state.processes,
        column_config={
            "Process":      st.column_config.TextColumn("Process ID", disabled=True),
            "Arrival Time": st.column_config.NumberColumn("Arrival Time", min_value=0, step=1),
            "Burst Time":   st.column_config.NumberColumn("Burst Time",   min_value=1, step=1),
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


with st.container(border=True):
    st.markdown("<h3>Simulation Controls</h3>", unsafe_allow_html=True)
    run = st.button("▶ Run Simulation", type="primary", use_container_width=True)

if run and valid:
    df      = st.session_state.processes.copy()
    quantum = st.session_state.quantum

    with st.spinner("Computing schedule…"):
        time.sleep(0.1)
        gantt, result, _ = compute(df, algo, quantum)

    with st.container(border=True):
        st.markdown("<h3>Gantt Chart</h3>", unsafe_allow_html=True)
        st.plotly_chart(draw_gantt(gantt, df), use_container_width=True, config={"displayModeBar": False})

    c_left, c_right = st.columns([1.5, 1])
    
    with c_left:
        with st.container(border=True):
            st.markdown("<h3>Output Table</h3>", unsafe_allow_html=True)
            st.markdown(result.to_html(classes="dataframe", index=False), unsafe_allow_html=True)
            
    with c_right:
        with st.container(border=True):
            st.markdown("<h3>Metrics</h3>", unsafe_allow_html=True)
            avg_wt  = result["Waiting Time"].mean()
            avg_tat = result["Turnaround Time"].mean()
            
            html_metrics = f"""
            <div class="metrics-container">
                <div class="metric-card">
                    <div class="metric-value">{avg_wt:.2f}</div>
                    <div class="metric-label">Avg Waiting Time</div>
                </div>
                <div class="metric-card purple">
                    <div class="metric-value">{avg_tat:.2f}</div>
                    <div class="metric-label">Avg Turnaround Time</div>
                </div>
            </div>
            """
            st.markdown(html_metrics, unsafe_allow_html=True)