"""My Quest page - manage personal aspirations and track progress."""

import streamlit as st
import sys
sys.path.insert(0, "..")

from data.mock_data import USERS, CATEGORIES
from utils.matching import find_matches_for_aspiration
from utils.points import get_tier, get_next_tier, progress_to_next_tier, xp_to_next_tier

st.set_page_config(page_title="My Quest - Builder Quest", page_icon="🎯", layout="wide")

# Get current user
current_user = USERS[0]  # khpeter for demo

st.markdown("# 🎯 My Quest")
st.markdown("*Set your aspirations, track your progress, and find people who can help.*")
st.markdown("---")

# Progress overview
tier = get_tier(current_user["xp"])
next_tier = get_next_tier(current_user["xp"])

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.markdown(f"### {tier['icon']} {tier['name']}")
    st.markdown(f"**{current_user['xp']} XP**")
with col2:
    if next_tier:
        st.markdown(f"**Progress to {next_tier['icon']} {next_tier['name']}**")
        st.progress(progress_to_next_tier(current_user["xp"]))
        st.caption(f"{xp_to_next_tier(current_user['xp'])} XP to go")
    else:
        st.markdown("### 🏔️ You've reached Legend status!")
        st.progress(1.0)
with col3:
    st.metric("Quests Active", len([a for a in current_user["aspirations"] if a["status"] == "active"]))
    st.metric("Completed", len([a for a in current_user["aspirations"] if a["status"] == "completed"]))

st.markdown("---")

# Active Aspirations
st.markdown("## Active Aspirations")

for asp in current_user["aspirations"]:
    if asp["status"] != "active":
        continue
    
    with st.expander(f"🎯 {asp['text']} — *{asp['category']}*", expanded=True):
        # Find matches
        matches = find_matches_for_aspiration(asp["text"], asp["category"], current_user["id"])
        
        if matches:
            st.markdown(f"**🔗 {len(matches)} potential helper(s) found:**")
            for match in matches[:3]:
                user = match["user"]
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.markdown(f"**{user['name']}** — {user['role']}, {user['location']}")
                    if match["matched_experiences"]:
                        for exp in match["matched_experiences"]:
                            st.markdown(f"  - ✓ *{exp}*")
                with col_b:
                    st.button(f"Connect", key=f"connect_{asp['id']}_{user['id']}")
        else:
            st.info("No matches yet — try broadening your aspiration or check back soon.")
        
        st.markdown("")
        col_prog, col_done = st.columns([3, 1])
        with col_prog:
            st.text_input("Add a milestone update:", key=f"milestone_{asp['id']}", placeholder="e.g., Submitted abstract draft...")
        with col_done:
            st.markdown("")
            st.markdown("")
            st.button("✅ Log Progress (+25 XP)", key=f"log_{asp['id']}")

st.markdown("---")

# Add new aspiration
st.markdown("## ➕ Add New Aspiration")

with st.form("new_aspiration"):
    new_text = st.text_input("What do you want to achieve?", placeholder="e.g., Relocate to the US, Present at a summit, Learn Rust...")
    new_category = st.selectbox("Category", CATEGORIES)
    new_description = st.text_area("Tell people more (optional)", placeholder="Any context that would help someone understand what you're looking for...")
    
    col_submit, col_help = st.columns(2)
    with col_submit:
        submitted = st.form_submit_button("🎯 Add to My Quests (+50 XP)", use_container_width=True)
    with col_help:
        post_help = st.form_submit_button("🤝 Also post to Help Board", use_container_width=True)
    
    if submitted or post_help:
        st.success("✅ Aspiration added! +50 XP earned.")
        st.balloons()
