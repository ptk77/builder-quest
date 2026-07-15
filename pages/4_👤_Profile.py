"""Profile page - manage your experience and see your impact."""

import streamlit as st
import sys
sys.path.insert(0, "..")

from data.mock_data import USERS, CATEGORIES
from utils.points import get_tier

st.set_page_config(page_title="Profile - Builder Quest", page_icon="👤", layout="wide")

current_user = USERS[0]
tier = get_tier(current_user["xp"])

st.markdown("# 👤 My Profile")
st.markdown("---")

# Profile header
col_avatar, col_info, col_stats = st.columns([1, 2, 1])

with col_avatar:
    st.markdown(f"## {tier['icon']}")
    st.markdown(f"### {tier['name']}")

with col_info:
    st.markdown(f"## {current_user['name']}")
    st.markdown(f"**{current_user['role']}**")
    st.markdown(f"📍 {current_user['location']} | {current_user['level']}")
    st.markdown(f"🏆 {current_user['xp']} XP")

with col_stats:
    st.metric("Helped", "3 people")
    st.metric("Quests", "2 active")

st.markdown("---")

# Experience Section
st.markdown("## 💼 My Experience")
st.markdown("*This is what people can find you for. The more specific, the better the matches.*")

for exp in current_user["experience"]:
    col_exp, col_cat = st.columns([4, 1])
    with col_exp:
        st.markdown(f"✓ **{exp['text']}**")
    with col_cat:
        st.markdown(f"`{exp['category']}`")

st.markdown("")

# Add new experience
with st.form("add_experience"):
    st.markdown("### ➕ Add Experience")
    exp_text = st.text_input("What have you done?", placeholder="e.g., Relocated from Germany to UK, Built CDK pipelines for 3 teams, Ran a book club...")
    exp_category = st.selectbox("Category", CATEGORIES)
    
    if st.form_submit_button("Add Experience (+30 XP)", use_container_width=True):
        st.success("✅ Experience added! Others can now find you for this.")

st.markdown("---")

# Interests — what you're open to helping with
st.markdown("## 🙋 Open to Help With")
st.markdown("*Let people know you're happy to chat about these topics.*")

open_to = [
    "International relocation advice",
    "Public sector deal strategy",
    "Python automation & tooling",
    "ProServe Sales process",
]

for topic in open_to:
    st.markdown(f"- 🟢 {topic}")

with st.form("add_open_to"):
    new_topic = st.text_input("Add a topic you're happy to help with:", placeholder="e.g., Writing promo docs, Navigating internal transfers...")
    if st.form_submit_button("Add Topic", use_container_width=True):
        st.success("✅ Added! You'll now show up in matches for this topic.")

st.markdown("---")

# Impact History
st.markdown("## 📊 My Impact")

tab_helped, tab_grown = st.tabs(["People I've Helped", "My Growth Log"])

with tab_helped:
    help_history = [
        {"who": "Marco Torres", "topic": "ProServe Sales process overview", "when": "2 weeks ago", "xp": 150},
        {"who": "Priya Kumar", "topic": "International relocation tips", "when": "1 month ago", "xp": 150},
        {"who": "Anonymous", "topic": "Deal strategy for government accounts", "when": "2 months ago", "xp": 100},
    ]
    
    for item in help_history:
        col_who, col_topic, col_when, col_xp = st.columns([2, 3, 1, 1])
        with col_who:
            st.markdown(f"**{item['who']}**")
        with col_topic:
            st.markdown(item["topic"])
        with col_when:
            st.caption(item["when"])
        with col_xp:
            st.markdown(f"+{item['xp']} XP")

with tab_grown:
    growth_log = [
        {"milestone": "Connected with Sarah for re:Invent coaching", "when": "1 week ago", "xp": 25},
        {"milestone": "Posted aspiration: Build AI/ML solution", "when": "3 weeks ago", "xp": 50},
        {"milestone": "Posted aspiration: Present at re:Invent 2027", "when": "1 month ago", "xp": 50},
        {"milestone": "Registered 3 experience areas", "when": "1 month ago", "xp": 90},
    ]
    
    for item in growth_log:
        col_ms, col_when, col_xp = st.columns([4, 1, 1])
        with col_ms:
            st.markdown(f"🎯 {item['milestone']}")
        with col_when:
            st.caption(item["when"])
        with col_xp:
            st.markdown(f"+{item['xp']} XP")
