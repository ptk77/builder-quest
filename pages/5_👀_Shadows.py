"""Shadow Opportunities - Open your real work to people who want to learn."""

import streamlit as st
import sys
sys.path.insert(0, "..")

from data.mock_data import USERS, CATEGORIES
from utils.matching import find_matches_for_aspiration

st.set_page_config(page_title="Shadow Opportunities - Builder Quest", page_icon="👀", layout="wide")

st.markdown("# 👀 Shadow Opportunities")
st.markdown("*Open your day-to-day work to people who want to learn. No extra prep needed — just let them observe.*")
st.markdown("---")

# Explanation
st.info("""
💡 **How it works:** You're already doing great work every day — meetings, presentations, architecture reviews, customer calls. 
Flag any event as "open to shadows" and we'll match it to someone who wants to learn that skill. 
They join, observe, and you both earn XP. Zero extra effort for you.
""")

st.markdown("---")

# Open a shadow opportunity
st.markdown("## 📅 Open a Shadow Spot")
st.markdown("*Turn any upcoming meeting or work session into a learning opportunity.*")

with st.form("new_shadow"):
    col1, col2 = st.columns(2)
    
    with col1:
        title = st.text_input("What's the event?", placeholder="e.g., Pre-sales meeting with UK MoD")
        event_date = st.date_input("Date")
        event_time = st.time_input("Time")
        duration = st.selectbox("Duration", ["30 min", "1 hour", "90 min", "2 hours", "Half day"])
    
    with col2:
        category = st.selectbox("What will they learn?", CATEGORIES)
        skill_tags = st.multiselect("Skill tags", [
            "Customer engagement", "Pre-sales", "Technical deep dive",
            "Architecture review", "Deal strategy", "Stakeholder management",
            "Presentation skills", "Negotiation", "Writing (6-pager/PR-FAQ)",
            "Operational review", "Hiring/interviewing", "Escalation handling",
            "Cross-team collaboration", "Executive briefing", "Sprint planning",
        ])
        max_shadows = st.number_input("Max shadow spots", min_value=1, max_value=5, value=1)
        notes = st.text_area("Context for the shadow (optional)", 
                           placeholder="e.g., This is a first meeting with a new prospect. Good for seeing how we open conversations and qualify opportunities.")
    
    col_sub1, col_sub2 = st.columns(2)
    with col_sub1:
        auto_match = st.checkbox("🎯 Auto-match to people with matching aspirations", value=True)
    with col_sub2:
        calendar_link = st.checkbox("📅 Add 'Shadow available' to my calendar event", value=True)
    
    if st.form_submit_button("👀 Open Shadow Spot (+75 XP)", use_container_width=True):
        st.success("✅ Shadow opportunity posted! Matching to aspirations now...")
        st.balloons()

st.markdown("---")

# Available shadow opportunities (from others)
st.markdown("## 🔍 Available Shadows — Matched to Your Quests")
st.markdown("*These are real work sessions from people whose day job matches what you want to learn.*")

# Mock shadow opportunities
shadows = [
    {
        "id": "s1",
        "host": USERS[1],  # Sarah Johnson
        "title": "re:Invent talk dry-run with SA team",
        "date": "22 Jul 2026",
        "time": "10:00 PST",
        "duration": "1 hour",
        "category": "Visibility",
        "skills": ["Presentation skills", "Technical deep dive"],
        "spots": 2,
        "spots_taken": 1,
        "notes": "Practising my re:Invent 2026 talk on advanced ECS patterns. Will do a full run-through with Q&A. Great if you want to see how talks are structured.",
        "match_reason": "Matches your quest: 'Present at re:Invent 2027'",
    },
    {
        "id": "s2",
        "host": USERS[1],  # Sarah Johnson
        "title": "ML pipeline architecture review",
        "date": "24 Jul 2026",
        "time": "14:00 PST",
        "duration": "90 min",
        "category": "Technical",
        "skills": ["Architecture review", "Technical deep dive"],
        "spots": 1,
        "spots_taken": 0,
        "notes": "Reviewing a customer's SageMaker pipeline architecture before we propose changes. You'll see how we assess, question, and recommend.",
        "match_reason": "Matches your quest: 'Build an AI/ML solution end-to-end'",
    },
    {
        "id": "s3",
        "host": USERS[4],  # James Liu
        "title": "Enterprise account QBR preparation",
        "date": "25 Jul 2026",
        "time": "09:00 AEST",
        "duration": "2 hours",
        "category": "Sales",
        "skills": ["Customer engagement", "Stakeholder management", "Deal strategy"],
        "spots": 1,
        "spots_taken": 0,
        "notes": "Prepping QBR materials for a large enterprise customer. Good for seeing how TAMs build executive narratives and identify expansion opportunities.",
        "match_reason": "Related to your experience in public sector sales",
    },
    {
        "id": "s4",
        "host": USERS[0],  # khpeter (you!)
        "title": "G2G pre-sales discovery call — UK Government",
        "date": "28 Jul 2026",
        "time": "11:00 BST",
        "duration": "1 hour",
        "category": "Sales",
        "skills": ["Pre-sales", "Customer engagement", "Deal strategy"],
        "spots": 1,
        "spots_taken": 0,
        "notes": "First meeting with a potential G2G customer. You'll see how we open, qualify, and set next steps. Ideal for anyone wanting to learn pre-sales in public sector.",
        "match_reason": "🟢 You're hosting this shadow",
    },
]

# Filter
filter_col1, filter_col2 = st.columns(2)
with filter_col1:
    filter_cat = st.selectbox("Filter by category", ["All — My matches first"] + CATEGORIES)
with filter_col2:
    filter_time = st.selectbox("Time frame", ["Next 2 weeks", "This week", "Next month"])

for shadow in shadows:
    host = shadow["host"]
    is_mine = host["id"] == "khpeter"
    spots_left = shadow["spots"] - shadow["spots_taken"]
    
    with st.container():
        col_main, col_action = st.columns([4, 1])
        
        with col_main:
            if is_mine:
                st.markdown(f"### 📣 {shadow['title']}")
                st.markdown(f"**You're hosting** | {shadow['date']} at {shadow['time']} | {shadow['duration']}")
            else:
                st.markdown(f"### {shadow['title']}")
                st.markdown(f"**{host['name']}** — {host['role']}, {host['location']} | {shadow['date']} at {shadow['time']} | {shadow['duration']}")
            
            st.markdown(f"🏷️ {', '.join(shadow['skills'])}")
            st.markdown(f"📝 *{shadow['notes']}*")
            st.markdown(f"🎯 **{shadow['match_reason']}**")
            st.caption(f"{'🟢' if spots_left > 0 else '🔴'} {spots_left}/{shadow['spots']} spot(s) available")
        
        with col_action:
            st.markdown("")
            st.markdown("")
            if is_mine:
                st.button("✏️ Edit", key=f"edit_{shadow['id']}", use_container_width=True)
            elif spots_left > 0:
                if st.button("🙋 Join", key=f"join_{shadow['id']}", use_container_width=True):
                    st.success("✅ Joined! Calendar invite sent. +50 XP for attending.")
            else:
                st.button("📋 Waitlist", key=f"wait_{shadow['id']}", use_container_width=True)
        
        st.markdown("---")

# Quick-open from calendar concept
st.markdown("## 💡 Quick-Open from Your Calendar")
st.markdown("""
*In a future integration, you'd see your upcoming meetings with a simple toggle:*
""")

# Mock calendar view
st.markdown("### 📅 Your week — 21-25 July 2026")

calendar_events = [
    {"day": "Mon", "time": "09:00", "title": "Team standup", "shadowable": False},
    {"day": "Mon", "time": "11:00", "title": "Pre-sales: HMRC Data Platform", "shadowable": True, "opened": False},
    {"day": "Tue", "time": "14:00", "title": "Architecture review: MOD workload", "shadowable": True, "opened": True},
    {"day": "Wed", "time": "10:00", "title": "1:1 with manager", "shadowable": False},
    {"day": "Wed", "time": "15:00", "title": "Proposal writing session", "shadowable": True, "opened": False},
    {"day": "Thu", "time": "09:00", "title": "G2G pipeline review", "shadowable": True, "opened": False},
    {"day": "Fri", "time": "11:00", "title": "Customer exec briefing", "shadowable": True, "opened": False},
]

for event in calendar_events:
    col_time, col_title, col_toggle = st.columns([1, 3, 2])
    with col_time:
        st.markdown(f"**{event['day']}** {event['time']}")
    with col_title:
        st.markdown(event["title"])
    with col_toggle:
        if event["shadowable"]:
            opened = st.toggle(
                "Open to shadows",
                value=event.get("opened", False),
                key=f"cal_{event['title']}",
            )
            if opened and not event.get("opened", False):
                st.caption("✅ +75 XP | Matching...")
        else:
            st.caption("—")
