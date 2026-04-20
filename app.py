import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Yashas C Gowda | Portfolio",
    page_icon="💻",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@300;400&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: #eef2fb;
    color: #1a2a6c;
}
.block-container { padding: 2rem 3rem 4rem; max-width: 1100px; }
h1,h2,h3 { font-family: 'Instrument Serif', serif; color: #1a2a6c; }
a { color: #2563eb; text-decoration: none; }
a:hover { text-decoration: underline; }

/* hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #dbe6ff 0%, #c7d7fc 100%);
    border: 1px solid rgba(37,99,235,0.15);
    border-radius: 24px;
    padding: 3rem 3.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; top: -80px; right: -80px;
    width: 320px; height: 320px; border-radius: 50%;
    background: rgba(37,99,235,0.1); filter: blur(80px);
    pointer-events: none;
}
.hero-kicker {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem; color: #1d6f42;
    letter-spacing: 0.12em; margin-bottom: 0.75rem;
}
.hero-name {
    font-size: 3.5rem; line-height: 1;
    letter-spacing: -0.03em; margin-bottom: 0.5rem;
    color: #1a2a6c;
}
.hero-name span { color: #2563eb; font-style: italic; }
.hero-tagline { font-size: 1rem; color: #3b5098; margin-bottom: 2rem; max-width: 520px; }
.hero-contacts { display: flex; flex-wrap: wrap; gap: 0.75rem; }
.pill {
    display: inline-block;
    background: rgba(37,99,235,0.08);
    border: 1px solid rgba(37,99,235,0.2);
    border-radius: 100px; padding: 0.35rem 1rem;
    font-size: 0.78rem; color: #1a2a6c;
}
.stat-row { display: flex; gap: 3rem; margin-top: 2rem; padding-top: 2rem; border-top: 1px solid rgba(37,99,235,0.15); }
.stat-num { font-family: 'Instrument Serif', serif; font-size: 2rem; color: #1a2a6c; }
.stat-num span { color: #2563eb; }
.stat-label { font-size: 0.65rem; color: #3b5098; text-transform: uppercase; letter-spacing: 0.1em; }

/* ── Section header ── */
.sec-header { display: flex; align-items: center; gap: 1rem; margin-bottom: 1.5rem; }
.sec-num { font-family: 'JetBrains Mono', monospace; font-size: 0.65rem; color: #2563eb; }
.sec-label { font-size: 0.65rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: #3b5098; }
.sec-line { flex: 1; height: 1px; background: rgba(37,99,235,0.15); }
.sec-title { font-size: 2rem; letter-spacing: -0.02em; margin-bottom: 1.5rem; color: #1a2a6c; }
.sec-title em { color: #2563eb; font-style: italic; }

/* ── Skill card ── */
.skill-card {
    background: #ffffff;
    border: 1px solid rgba(37,99,235,0.15);
    border-radius: 16px; padding: 1.4rem 1.6rem;
    height: 100%;
    border-top: 2px solid #2563eb;
}
.skill-title { font-family: 'JetBrains Mono', monospace; font-size: 0.62rem; color: #2563eb; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 0.75rem; }
.chip-row { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.chip { background: #eef2fb; border: 1px solid rgba(37,99,235,0.15); border-radius: 8px; padding: 0.25rem 0.65rem; font-size: 0.76rem; color: #1a2a6c; }

/* ── Project card ── */
.proj-card {
    background: #ffffff;
    border: 1px solid rgba(37,99,235,0.15);
    border-radius: 20px; padding: 1.75rem;
    height: 100%;
}
.proj-icon { font-size: 1.8rem; margin-bottom: 1rem; }
.proj-name { font-family: 'Instrument Serif', serif; font-size: 1.2rem; margin-bottom: 0.6rem; color: #1a2a6c; }
.proj-desc { font-size: 0.83rem; color: #3b5098; line-height: 1.65; margin-bottom: 1rem; }
.ptag { font-family: 'JetBrains Mono', monospace; font-size: 0.62rem; color: #2563eb; border: 1px solid rgba(37,99,235,0.2); border-radius: 4px; padding: 0.18rem 0.45rem; display: inline-block; margin: 0.15rem; background: #eef2fb; }

/* ── Timeline ── */
.tl-item { border-left: 1px solid rgba(37,99,235,0.3); padding-left: 1.5rem; margin-bottom: 2.5rem; position: relative; }
.tl-dot { width: 12px; height: 12px; border-radius: 50%; background: #eef2fb; border: 2px solid #2563eb; position: absolute; left: -7px; top: 4px; box-shadow: 0 0 10px rgba(37,99,235,0.3); }
.tl-period { font-family: 'JetBrains Mono', monospace; font-size: 0.65rem; color: #1d6f42; letter-spacing: 0.08em; margin-bottom: 0.4rem; }
.tl-title { font-family: 'Instrument Serif', serif; font-size: 1.35rem; margin-bottom: 0.2rem; color: #1a2a6c; }
.tl-org { font-size: 0.78rem; color: #3b5098; font-weight: 600; margin-bottom: 0.75rem; letter-spacing: 0.05em; }
.tl-point { font-size: 0.84rem; color: #3b5098; padding-left: 1rem; position: relative; margin-bottom: 0.4rem; line-height: 1.6; }
.tl-point::before { content: '▸'; position: absolute; left: 0; color: #2563eb; font-size: 0.65rem; top: 2px; }

/* ── Achievement card ── */
.ach-card { background: #ffffff; border: 1px solid rgba(37,99,235,0.15); border-radius: 20px; padding: 1.75rem; display: flex; gap: 1.25rem; align-items: flex-start; }
.ach-medal { font-size: 2.2rem; filter: drop-shadow(0 4px 12px rgba(247,194,106,0.5)); }
.ach-title { font-family: 'Instrument Serif', serif; font-size: 1.1rem; margin-bottom: 0.4rem; color: #1a2a6c; }
.ach-desc { font-size: 0.83rem; color: #3b5098; line-height: 1.6; }

/* ── Education card ── */
.edu-card { background: #ffffff; border: 1px solid rgba(37,99,235,0.15); border-radius: 14px; padding: 1.25rem 1.5rem; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.75rem; }
.edu-card.primary { border-left: 3px solid #2563eb; }
.edu-degree { font-weight: 600; font-size: 0.95rem; margin-bottom: 0.15rem; color: #1a2a6c; }
.edu-school { font-size: 0.8rem; color: #3b5098; }
.edu-badge { font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: #2563eb; border: 1px solid rgba(37,99,235,0.3); border-radius: 8px; padding: 0.3rem 0.8rem; white-space: nowrap; background: #eef2fb; }

/* ── Contact strip ── */
.contact-strip { background: #ffffff; border: 1px solid rgba(37,99,235,0.15); border-radius: 20px; padding: 2rem; display: flex; flex-wrap: wrap; gap: 1rem; justify-content: center; margin-top: 1rem; }
.contact-link { display: inline-block; border: 1px solid rgba(37,99,235,0.2); border-radius: 100px; padding: 0.55rem 1.3rem; font-size: 0.8rem; color: #1a2a6c; background: #eef2fb; }
</style>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════
# HERO
# ════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
  <div class="hero-kicker">// Available for opportunities · Bangalore, India</div>
  <div class="hero-name">Yashas <span>C Gowda</span></div>
  <div class="hero-tagline">
    B.E. Computer Science student at City Engineering College, VTU —
    building practical web apps and intelligent systems.
  </div>
  <div class="hero-contacts">
    <span class="pill">📞 +91 89515 53366</span>
    <span class="pill">✉️ yashasg434@gmail.com</span>
    <span class="pill"><a href="https://linkedin.com/in/yashas-gowda-50a7a7313" target="_blank">🔗 LinkedIn</a></span>
    <span class="pill"><a href="https://github.com/YashasCGowda" target="_blank">🐙 GitHub</a></span>
  </div>
  <div class="stat-row">
    <div><div class="stat-num">5<span>+</span></div><div class="stat-label">Projects Built</div></div>
    <div><div class="stat-num">2<span>×</span></div><div class="stat-label">Award Winner</div></div>
    <div><div class="stat-num">2<span>+</span></div><div class="stat-label">Internships</div></div>
    <div><div class="stat-num">'26</div><div class="stat-label">Graduating</div></div>
  </div>
</div>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════
# SKILLS
# ════════════════════════════════════════════════════════════════
st.markdown("""
<div class="sec-header">
  <span class="sec-num">01 /</span>
  <span class="sec-label">Technical Skills</span>
  <div class="sec-line"></div>
</div>
<h2 class="sec-title">What I <em>work with</em></h2>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
skills = [
    ("// Languages",  ["Python", "JavaScript"]),
    ("// Frontend",   ["HTML5", "CSS3", "React", "Angular", "Bootstrap", "Tailwind CSS"]),
    ("// Backend",    ["Django", "Flask", "FastAPI", "REST API", "Docker", "MongoDB"]),
    ("// ML & Data",  ["Scikit-learn", "NumPy", "Pandas", "Matplotlib", "NLP", "TF-IDF"]),
]
for col, (title, chips) in zip([c1, c2, c3, c4], skills):
    chip_html = "".join(f'<span class="chip">{c}</span>' for c in chips)
    col.markdown(f"""
    <div class="skill-card">
      <div class="skill-title">{title}</div>
      <div class="chip-row">{chip_html}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════
# PROJECTS
# ════════════════════════════════════════════════════════════════
st.markdown("""
<div class="sec-header">
  <span class="sec-num">02 /</span>
  <span class="sec-label">Selected Projects</span>
  <div class="sec-line"></div>
</div>
<h2 class="sec-title">Things I've <em>built</em></h2>
""", unsafe_allow_html=True)

projects = [
    ("🌱", "Sustainable AI Toolkit",
     "Modular AI toolkit for carbon offset calculation, route optimization, and predictive analytics. Containerized with Docker & Docker Compose. MongoDB handles seamless ML–database interaction.",
     ["Python", "FastAPI", "MongoDB", "Docker", "ML"]),
    ("⚡", "Energy AI Project",
     "Energy analytics system with anomaly detection and time-series forecasting. Applied ML to detect abnormal usage and predict future consumption from real datasets.",
     ["Python", "Scikit-Learn", "Time-Series", "Pandas"]),
    ("🔐", "Phishing URL Checker",
     "Web app to detect and flag malicious URLs using ML and URL pattern analysis. Real-time validation with a user-friendly interface for secure browsing.",
     ["Python", "ML", "Real-Time"]),
    ("🍔", "Food Ordering App",
     "Full-stack food ordering platform — user auth, menu browsing, cart and order placement. Built with Django & SQLite backend and a responsive JS frontend.",
     ["Django", "SQLite", "HTML/CSS/JS"]),
    ("📐", "Maths with Python",
     "Mathematical models and algorithms using NumPy, SciPy, SymPy. Rich data visualizations with Matplotlib and Seaborn to present complex computations.",
     ["NumPy", "SciPy", "SymPy", "Matplotlib"]),
]

col1, col2, col3 = st.columns(3)
cols = [col1, col2, col3]
for i, (icon, name, desc, tags) in enumerate(projects):
    tag_html = "".join(f'<span class="ptag">{t}</span>' for t in tags)
    cols[i % 3].markdown(f"""
    <div class="proj-card">
      <div class="proj-icon">{icon}</div>
      <div class="proj-name">{name}</div>
      <div class="proj-desc">{desc}</div>
      <div>{tag_html}</div>
    </div><br>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════
# INTERNSHIP
# ════════════════════════════════════════════════════════════════
st.markdown("""
<div class="sec-header">
  <span class="sec-num">03 /</span>
  <span class="sec-label">Experience</span>
  <div class="sec-line"></div>
</div>
<h2 class="sec-title">Where I've <em>worked</em></h2>
""", unsafe_allow_html=True)

internships = [
    ("FEB 2025 — MAR 2025", "AI Resume Screening & Ranking System", "Tech Saksham & AICTE", [
        "AI-powered system using Python, Scikit-learn & NLP to extract skills, classify resumes, and rank candidates by job fit.",
        "Implemented TF-IDF feature extraction and candidate scoring for faster, more accurate shortlisting.",
        "Built a scalable Flask backend with REST APIs and a clean UI for resume uploads and ranked result viewing.",
    ]),
    ("DEC 2024 — JAN 2025", "Digital Payment Wallet — Paytm Clone", "EY & AICTE", [
        "Full digital wallet with Python, Django REST Framework & MySQL — OTP/email verification and full transaction workflows.",
        "Backend modules for add money, send money, balance, and transaction history with optimized queries.",
        "Responsive frontend integrated with Python REST APIs for real-time, accurate payment experience.",
    ]),
]

for period, title, org, points in internships:
    pts = "".join(f'<div class="tl-point">{p}</div>' for p in points)
    st.markdown(f"""
    <div class="tl-item">
      <div class="tl-dot"></div>
      <div class="tl-period">{period}</div>
      <div class="tl-title">{title}</div>
      <div class="tl-org">{org}</div>
      {pts}
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════
# ACHIEVEMENTS
# ════════════════════════════════════════════════════════════════
st.markdown("""
<div class="sec-header">
  <span class="sec-num">04 /</span>
  <span class="sec-label">Achievements</span>
  <div class="sec-line"></div>
</div>
<h2 class="sec-title">Awards & <em>recognition</em></h2>
""", unsafe_allow_html=True)

a1, a2 = st.columns(2)
a1.markdown("""
<div class="ach-card">
  <div class="ach-medal">🥈</div>
  <div>
    <div class="ach-title">2nd Place — Hackathon</div>
    <div class="ach-desc">Developed an AI-powered system to analyze, track, and predict carbon emissions using real-time data and machine learning models.</div>
  </div>
</div>
""", unsafe_allow_html=True)
a2.markdown("""
<div class="ach-card">
  <div class="ach-medal">🥈</div>
  <div>
    <div class="ach-title">2nd Place — Project Exhibition</div>
    <div class="ach-desc">Recognized for building strong mathematical foundations through Python-based calculations, visualizations, and systematic problem-solving.</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════
# EDUCATION
# ════════════════════════════════════════════════════════════════
st.markdown("""
<div class="sec-header">
  <span class="sec-num">05 /</span>
  <span class="sec-label">Education</span>
  <div class="sec-line"></div>
</div>
<h2 class="sec-title">Academic <em>background</em></h2>

<div class="edu-card primary">
  <div>
    <div class="edu-degree">B.E. — Computer Science & Engineering</div>
    <div class="edu-school">City Engineering College, VTU · Bangalore, India</div>
  </div>
  <div class="edu-badge">2022 – 2026</div>
</div>

<div class="edu-card">
  <div>
    <div class="edu-degree">Pre-University — PCMB</div>
    <div class="edu-school">PES PU College · Bangalore, India</div>
  </div>
  <div class="edu-badge">2020 – 2022</div>
</div>

<div class="edu-card">
  <div>
    <div class="edu-degree">Secondary School Leaving Certificate</div>
    <div class="edu-school">Holy Child English High School · Bangalore, India</div>
  </div>
  <div class="edu-badge">2020</div>
</div>

<br>

<div class="contact-strip">
  <span class="contact-link">📞 +91 89515 53366</span>
  <span class="contact-link">✉️ yashasg434@gmail.com</span>
  <span class="contact-link"><a href="https://linkedin.com/in/yashas-gowda-50a7a7313" target="_blank">🔗 LinkedIn</a></span>
  <span class="contact-link"><a href="https://github.com/YashasCGowda" target="_blank">🐙 GitHub</a></span>
</div>

<br><br>
<div style="text-align:center; font-family:'JetBrains Mono',monospace; font-size:0.65rem; color:#3b5098;">
  &lt;/ Yashas C Gowda · 2025 · Built with Streamlit &gt;
</div>
""", unsafe_allow_html=True)
