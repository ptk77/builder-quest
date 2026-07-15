"""Help Board - Browse and respond to help requests from other builders."""

import streamlit as st
import sys
sys.path.insert(0, "..")

from data.mock_data import USERS, HELP_REQUESTS, CATEGORIES
from utils.matching import find_help_matches

st.set_page_config(page_title="Help Board - Builder Quest", page_icon="🤝", layout="wide")

st.markdown("# 🤝 Help Board")
st.markdown("*People are looking for help. Your experience could be exactly what they need.*")
st.markdown("---")

# Filters
col_filter1, col_filter2, col_filter3 = st.columns(3)
with col_filter1:
    filter_category = st.selectbox("Filter by category", ["All"] + CATEGORIES)
with col_filter2:
    filter_status = st.selectbox("Status", ["Open", "All", "Matched"])
with col_filter3:
    filter_match = st.checkbox("🎯 Show only my matches", value=False)

st.markdown("---")

# Help requests
for req in HELP_REQUESTS:
    # Apply filters
    if filter_category != "All" and req["category"] != filter_category:
        continue
    if filter_status == "Open" and req["status"] != "open":
        continue
    
    # Get seeker info
    seeker = next((u for u in USERS if u["id"] == req["seeker_id"]), None)
    if not seeker:
        continue
    
    # Check if current user's experience matches
    matches = find_help_matches(req)
    current_user_matches = any(m["user"]["id"] == "khpeter" for m in matches)
    
    if filter_match and not current_user_matches:
        continue
    
    # Display the request card
    with st.container():
        col_main, col_action = st.columns([4, 1])
        
        with col_main:
            match_badge = "🟢 **Your experience matches!**" if current_user_matches else ""
            st.markdown(f"### {req['title']}")
            st.markdown(f"**{seeker['name']}** — {seeker['role']}, {seeker['location']} | `{req['category']}`")
            st.markdown(req["description"])
            if match_badge:
                st.markdown(match_badge)
            st.caption(f"💬 {req['responses']} response(s) so far")
        
        with col_action:
            st.markdown("")
            st.markdown("")
            if st.button("🙋 I can help!", key=f"help_{req['id']}", use_container_width=True):
                st.success("✅ Response sent! +100 XP when you connect.")
            st.button("💬 Ask more", key=f"ask_{req['id']}", use_container_width=True)
        
        st.markdown("---")

# Post your own request
st.markdown("## 📣 Post a Help Request")
st.markdown("*Let others know what you're looking for. Be specific — it helps people decide if they can help.*")

with st.form("new_help_request"):
    title = st.text_input("Title", placeholder="e.g., Looking for re:Invent speaker coaching")
    description = st.text_area("What do you need help with?", placeholder="Be specific about what you're looking for, what you've tried, and what kind of help would be most useful...")
    category = st.selectbox("Category", CATEGORIES)
    
    if st.form_submit_button("📣 Post Request (+50 XP)", use_container_width=True):
        st.success("✅ Request posted! We'll notify people whose experience matches.")
        st.balloons()
