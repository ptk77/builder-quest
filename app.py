"""Builder Quest - Gamified Career Development for AWS Employees."""

import streamlit as st

st.set_page_config(
    page_title="Builder Quest",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for a polished look
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #FF9900, #FF6600);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-top: 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border-radius: 12px;
        padding: 20px;
        color: white;
        text-align: center;
    }
    .stMetric {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 15px;
        border-left: 4px solid #FF9900;
    }
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #232f3e, #1a2332);
    }
    div[data-testid="stSidebar"] .stMarkdown {
        color: white;
    }
    .help-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        border-left: 4px solid #FF9900;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## 🚀 Builder Quest")
    st.markdown("---")
    st.markdown("**Logged in as:**")
    st.markdown("Peter Khalil")
    st.markdown("*Senior ProServe Sales Manager*")
    st.markdown("📍 UK | L7")
    st.markdown("---")
    st.markdown("### 🧭 Pathfinder")
    st.progress(0.33)
    st.caption("1,250 / 1,750 XP to Trailblazer")
    st.markdown("---")
    st.markdown("##### Quick Stats")
    st.markdown("🎯 2 active quests")
    st.markdown("🤝 3 people helped")
    st.markdown("📅 Joined Mar 2026")


# Main content
st.markdown('<p class="main-header">Builder Quest</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Grow your career. Help others grow theirs.</p>', unsafe_allow_html=True)
st.markdown("")

# Dashboard
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Your XP", "1,250", "+150 this week")
with col2:
    st.metric("Active Quests", "2", "")
with col3:
    st.metric("People Helped", "3", "+1 this month")
with col4:
    st.metric("Open Requests", "5", "2 match your skills")

st.markdown("---")

# Two-column layout
left, right = st.columns(2)

with left:
    st.markdown("### 🎯 Your Active Quests")
    
    with st.container():
        st.markdown("""
        <div class="help-card">
            <strong>Present at re:Invent 2027</strong><br>
            <span style="color: #888;">Category: Visibility</span><br>
            <span style="color: #FF9900;">● In Progress</span> — 1 match found
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="help-card">
            <strong>Build an AI/ML solution end-to-end</strong><br>
            <span style="color: #888;">Category: Technical</span><br>
            <span style="color: #FF9900;">● In Progress</span> — 2 matches found
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    if st.button("➕ Add New Quest", use_container_width=True):
        st.switch_page("pages/1_🎯_My_Quest.py")

with right:
    st.markdown("### 🤝 People Need Your Help")
    
    st.markdown("""
    <div class="help-card">
        <strong>How to break into ProServe Sales from TAM</strong><br>
        <span style="color: #888;">James Liu — Senior TAM, Australia</span><br>
        <span style="color: #28a745;">✓ Your experience matches</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="help-card">
        <strong>Advice on US relocation process</strong><br>
        <span style="color: #888;">Priya Kumar — ProServe Consultant, India</span><br>
        <span style="color: #28a745;">✓ Your experience matches</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("")
    if st.button("🔍 Browse All Requests", use_container_width=True):
        st.switch_page("pages/2_🤝_Help_Board.py")

st.markdown("---")

# Shadow opportunities section
st.markdown("### 👀 Shadow Opportunities This Week")
shadow_col1, shadow_col2 = st.columns(2)

with shadow_col1:
    st.markdown("""
    <div class="help-card">
        <strong>🟢 re:Invent talk dry-run</strong><br>
        <span style="color: #888;">Sarah Johnson — 22 Jul, 10:00 PST</span><br>
        <span style="color: #28a745;">✓ Matches: "Present at re:Invent 2027"</span><br>
        <span style="color: #FF9900;">1 spot left</span>
    </div>
    """, unsafe_allow_html=True)

with shadow_col2:
    st.markdown("""
    <div class="help-card">
        <strong>🟢 ML pipeline architecture review</strong><br>
        <span style="color: #888;">Sarah Johnson — 24 Jul, 14:00 PST</span><br>
        <span style="color: #28a745;">✓ Matches: "Build an AI/ML solution"</span><br>
        <span style="color: #FF9900;">1 spot available</span>
    </div>
    """, unsafe_allow_html=True)

if st.button("👀 Browse All Shadow Opportunities", use_container_width=True):
    st.switch_page("pages/5_👀_Shadows.py")

st.markdown("---")

# Recent Activity Feed
st.markdown("### 📰 Recent Activity")
activities = [
    "🏆 **Sarah Johnson** earned *Trailblazer* tier — helped 10 people!",
    "🤝 **Marco Torres** connected with a mentor for SA interview prep",
    "🎯 **Priya Kumar** completed milestone: *Led first engagement solo*",
    "💬 **James Liu** responded to your re:Invent speaker coaching request",
    "🌱 **New quest posted:** 'Write my first 6-pager' — can you help?",
]
for activity in activities:
    st.markdown(f"- {activity}")
