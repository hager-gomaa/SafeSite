import streamlit as st
from pathlib import Path
import hashlib

from video_analysis import analyze_video, load_model


st.set_page_config(
    page_title="SafeSite AI | Construction Safety",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    :root { --ink:#111827; --muted:#64748b; --blue:#536dfe; --green:#00b981; --line:#e4eaf2; }
    html, body, [class*="css"] { font-family: Inter, sans-serif; }
    .stApp { background:#f5f7fb; color:var(--ink); }
    [data-testid="stHeader"] { background:transparent; }
    .block-container { max-width:1440px; padding-top:1.2rem; padding-bottom:3rem; }
    .topbar { background:#fff; border:1px solid var(--line); border-radius:18px; padding:15px 22px; display:flex; align-items:center; justify-content:space-between; margin-bottom:38px; }
    .brand { display:flex; align-items:center; gap:13px; }
    .brand-icon { width:46px; height:46px; border-radius:15px; background:#edf2ff; display:grid; place-items:center; font-size:24px; }
    .brand-name { font-size:18px; font-weight:800; color:#15203a; line-height:1.2; }
    .brand-sub { font-size:12px; color:#748198; margin-top:3px; }
    .nav { color:#596780; font-size:14px; font-weight:600; display:flex; gap:34px; }
    .hero { text-align:center; margin:10px auto 28px; }
    .eyebrow { display:inline-block; border:1px solid var(--line); background:#fff; border-radius:999px; padding:9px 17px; color:#5269ed; font-size:13px; margin-bottom:18px; }
    .hero h1 { color:#111827; font-size:clamp(34px,4vw,54px); letter-spacing:-2px; margin:0; font-weight:800; }
    .hero p { color:#718096; font-size:17px; margin:10px 0 0; }
    .choice-row { display:grid; grid-template-columns:1fr 1fr; gap:16px; max-width:950px; margin:0 auto 32px; }
    .choice { background:white; border:1.5px solid #6678ff; border-radius:20px; padding:19px 23px; box-shadow:0 12px 35px rgba(31,48,86,.05); }
    .choice.green { border-color:#00bc82; }
    .choice-title { color:#172033; font-weight:700; font-size:16px; }
    .choice-desc { color:#718096; font-size:13px; margin:5px 0 8px; }
    .choice-link { color:#5269ed; font-size:13px; }
    .choice.green .choice-link { color:#00a774; }
    .panel { background:#fff; border:1px solid var(--line); border-radius:20px; padding:24px; box-shadow:0 12px 40px rgba(31,48,86,.05); margin:0 auto 22px; }
    .panel h3 { margin:0 0 16px; color:#162039; font-size:19px; }
    .hint { color:var(--muted); font-size:13px; }
    .metric { background:white; border:1px solid var(--line); border-radius:16px; padding:18px 20px; min-height:112px; }
    .metric-label { color:#758198; font-size:12px; font-weight:600; }
    .metric-value { color:#172033; font-size:29px; font-weight:800; margin-top:7px; }
    .metric-note { color:#8490a3; font-size:11px; margin-top:2px; }
    .pill { display:inline-block; border-radius:999px; padding:5px 10px; font-size:11px; font-weight:700; }
    .high { background:#fff0ef; color:#d4473e; }
    .medium { background:#fff5df; color:#b77905; }
    .low { background:#e8faf3; color:#07895d; }
    .small-note { color:#8490a3; font-size:12px; }
    div[data-testid="stFileUploader"] { border:1px dashed #aeb9d1; border-radius:15px; padding:15px; background:#fbfcff; }
    div.stButton > button { border-radius:11px; font-weight:700; min-height:43px; }
    footer {visibility:hidden;}
    @media(max-width:750px){ .choice-row{grid-template-columns:1fr}.nav{gap:12px;font-size:12px}.hero p{font-size:14px}.topbar{padding:12px} }
    </style>
    """,
    unsafe_allow_html=True,
)


def header():
    st.markdown(
        """
        <div class="topbar">
          <div class="brand"><div class="brand-icon">🏗️</div><div>
            <div class="brand-name">SafeSite AI</div><div class="brand-sub">Construction Safety Intelligence</div>
          </div></div>
          <div class="nav"><span>🎥 &nbsp;Video Analysis</span><span>Dashboard</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def upload_page():
    st.markdown(
        """
        <div class="hero">
          <div class="eyebrow">🦺 &nbsp; AI-Powered Construction Safety</div>
          <h1>Make every site safer</h1>
          <p>Upload a site video to review PPE compliance, safety events, and risk indicators.</p>
        </div>
        <div class="choice-row">
          <div class="choice"><div class="choice-title">📹 &nbsp; Upload Site Video</div>
            <div class="choice-desc">Analyze a recorded construction site video.</div><div class="choice-link">↓ Upload a video below</div>
          </div>
          <div class="choice green"><div class="choice-title">📊 &nbsp; Safety Dashboard</div>
            <div class="choice-desc">Review violations, risk levels, and recent activity.</div><div class="choice-link">View dashboard →</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.65, 1], gap="large")
    with left:
        st.markdown('<div class="panel"><h3>Upload a site video</h3><div class="hint">Supported formats: MP4, MOV, AVI · For the demo, use a short clip.</div>', unsafe_allow_html=True)
        uploaded = st.file_uploader("Choose a video", type=["mp4", "mov", "avi"], label_visibility="collapsed")
        if uploaded:
            st.video(uploaded)
            st.caption(f"Selected video · {uploaded.name} · {uploaded.size / (1024 * 1024):.1f} MB")
        else:
            st.info("Your video preview and analysis summary will appear here after you select a file.", icon="🎞️")
        analyze = st.button("Analyze video", type="primary", use_container_width=True, disabled=uploaded is None)
        st.markdown('</div>', unsafe_allow_html=True)
        if analyze and uploaded is not None:
            indicator = st.progress(0.0, text="Analyzing video…")
            try:
                content = uploaded.getvalue()
                model = load_model()
                result = analyze_video(model, content, Path(uploaded.name).suffix.lower(),
                                       lambda value: indicator.progress(value, text="Analyzing video…"))
                st.session_state["analysis"] = result
                st.session_state["analysis_hash"] = hashlib.sha256(content).hexdigest()
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")
            finally:
                indicator.empty()

    result = st.session_state.get("analysis")
    if uploaded is None or (result and st.session_state.get("analysis_hash") != hashlib.sha256(uploaded.getvalue()).hexdigest()):
        result = None
    with right:
        st.markdown('<div class="panel"><h3>Analysis overview</h3><div class="hint">Results are shown here after video analysis.</div><br>', unsafe_allow_html=True)
        metrics = [
            ("Worker tracks", str(result["worker_tracks"]) if result else "—", "Temporary track IDs" if result else "No analysis yet"),
            ("Flagged frames", str(result["flagged_frames"]) if result else "—", "Explicit NO-PPE detections" if result else "No analysis yet"),
            ("Duration", f'{result["duration"]:.1f}s' if result else "—", "Processed video" if result else "Waiting for video"),
        ]
        for label, value, note in metrics:
            st.markdown(f'<div class="metric" style="margin-bottom:12px"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if result:
        st.subheader("Detection review")
        st.caption("Sampled frames are shown for review. Flagged frames require human confirmation.")
        if result["samples"]:
            index = st.selectbox("Sample frame", range(len(result["samples"])),
                                 format_func=lambda i: f'{result["samples"][i]["time"]:.1f}s')
            sample = result["samples"][index]
            st.image(sample["image"], caption=" · ".join(sample["labels"]) or "No explicit NO-PPE label in this frame")
        st.write("Detection counts across all frames")
        st.dataframe([{"Class": name, "Frame detections": count}
                      for name, count in result["class_counts"].items()], hide_index=True)

    st.markdown('<div class="panel"><h3>What the analysis can show</h3>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    for col, icon, title, desc in [
        (c1, "🦺", "PPE compliance", "Worker and visible PPE detections, with uncertain cases flagged for review."),
        (c2, "📍", "Safety zones", "Events involving configured restricted zones and hazardous areas."),
        (c3, "⚠️", "Risk indicators", "Event severity and contributing factors to help prioritize review."),
    ]:
        with col:
            st.markdown(f"**{icon} &nbsp; {title}**  \n<span class='small-note'>{desc}</span>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


def dashboard_page():
    st.markdown('<div class="hero"><div class="eyebrow">📈 &nbsp; Site Safety Overview</div><h1>Safety Dashboard</h1><p>Review recent site indicators and reported safety events.</p></div>', unsafe_allow_html=True)
    cols = st.columns(4)
    result = st.session_state.get("analysis")
    values = [("VIDEOS ANALYZED", "1" if result else "0", "Current session"),
              ("WORKER TRACKS", str(result["worker_tracks"]) if result else "—", "Latest analysis"),
              ("FLAGGED FRAMES", str(result["flagged_frames"]) if result else "—", "Review required"),
              ("FRAMES PROCESSED", str(result["frames_processed"]) if result else "—", "Latest analysis")]
    for col, (label, value, note) in zip(cols, values):
        with col:
            st.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)
    st.write("")
    a, b = st.columns([1.25, 1], gap="large")
    with a:
        st.markdown('<div class="panel"><h3>Detection counts</h3><div class="hint">Counts across frames in the latest analysis.</div></div>', unsafe_allow_html=True)
        if result and result["class_counts"]:
            st.bar_chart([{"Class": name, "Count": count} for name, count in result["class_counts"].items()],
                         x="Class", y="Count")
        else:
            st.info("Analyze a video to see detection counts.")
    with b:
        st.markdown('<div class="panel"><h3>Flagged samples</h3><div class="hint">Sampled frames for review.</div></div>', unsafe_allow_html=True)
        if result:
            st.dataframe([{"Time (s)": round(s["time"], 1), "Detection": ", ".join(s["labels"])}
                          for s in result["samples"] if s["labels"]], use_container_width=True, hide_index=True)
        else:
            st.info("No analysis in this session.")


header()
page = st.radio("Navigation", ["Video Analysis", "Dashboard"], horizontal=True, label_visibility="collapsed")
if page == "Video Analysis":
    upload_page()
else:
    dashboard_page()

st.markdown("<div style='text-align:center;color:#94a0b3;font-size:11px;padding:14px'>SafeSite AI · Construction Safety Intelligence · Demo interface</div>", unsafe_allow_html=True)
