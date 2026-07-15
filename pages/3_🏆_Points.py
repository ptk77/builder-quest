"""Points & Leaderboard - XP dashboard and badge showcase."""

import streamlit as st
import sys
sys.path.insert(0, "..")

from data.mock_data import USERS, TIERS, POINT_ACTIONS
from utils.points import get_tier, progress_to_next_tier

st.set_page_config(page_title="Points - Builder Quest", page_icon="🏆", layout="wide")

st.markdown("# 🏆 Points & Progress")
st.markdown("*Earn XP by growing yourself AND helping others. This isn't a competition — it's a journey.*")
st.markdown("---")

# Tier visualization
st.markdown("## Your Journey")
current_user = USERS[0]
current_tier = get_tier(current_user["xp"])

tier_cols = st.columns(len(TIERS))
for i, tier in enumerate(TIERS):
    with tier_cols[i]:
        is_current = tier["name"] == current_tier["name"]
        is_achieved = current_user["xp"] >= tier["min_xp"]
        
        if is_current:
            st.markdown(f"### {tier['icon']}")
            st.markdown(f"**→ {tier['name']} ←**")
            st.markdown(f"*You are here*")
        elif is_achieved:
            st.markdown(f"### {tier['icon']}")
            st.markdown(f"~~{tier['name']}~~")
            st.markdown(f"*✓ Achieved*")
        else:
            st.markdown(f"### 🔒")
            st.markdown(f"{tier['name']}")
            st.markdown(f"*{tier['min_xp']} XP*")

st.markdown("---")

# How to earn points
st.markdown("## How to Earn XP")
st.markdown("*Every action that helps you grow or helps someone else grow earns points.*")

col_grow, col_help = st.columns(2)

with col_grow:
    st.markdown("### 🌱 Growing Yourself")
    st.markdown("""
    | Action | XP |
    |--------|-----|
    | Post an aspiration | +50 |
    | Update progress on aspiration | +25 |
    | Complete a milestone | +200 |
    | Register new experience | +30 |
    """)

with col_help:
    st.markdown("### 🤝 Helping Others")
    st.markdown("""
    | Action | XP |
    |--------|-----|
    | Respond to a help request | +100 |
    | Have a mentoring session | +150 |
    | Get positive feedback from seeker | +75 |
    | Refer someone to a better match | +50 |
    """)

st.markdown("---")

# Community Progress (not competitive — just inspiring)
st.markdown("## 🌍 Community Highlights")
st.markdown("*Celebrating builders who are growing and giving back.*")

# Sort by XP for display
sorted_users = sorted(USERS, key=lambda u: u["xp"], reverse=True)

for i, user in enumerate(sorted_users):
    tier = get_tier(user["xp"])
    progress = progress_to_next_tier(user["xp"])
    
    col_name, col_tier, col_progress, col_xp = st.columns([2, 1, 2, 1])
    
    with col_name:
        st.markdown(f"**{user['name']}**")
        st.caption(f"{user['role']} — {user['location']}")
    with col_tier:
        st.markdown(f"{tier['icon']} {tier['name']}")
    with col_progress:
        st.progress(progress)
    with col_xp:
        st.markdown(f"**{user['xp']} XP**")

st.markdown("---")

# Badges
st.markdown("## 🎖️ Badges")
st.markdown("*Unlock badges by reaching milestones. Badges show up on your profile.*")

badge_cols = st.columns(4)
badges = [
    ("🌱", "First Steps", "Post your first aspiration", True),
    ("🤝", "First Helper", "Respond to your first help request", True),
    ("🔗", "Connector", "Make 5 successful matches", True),
    ("🎯", "Goal Getter", "Complete 3 aspirations", False),
    ("⭐", "Super Helper", "Help 10 different people", False),
    ("🌍", "Global Builder", "Connect with people in 3+ regions", True),
    ("📣", "Voice", "Post a help request that gets 5+ responses", False),
    ("🏔️", "Summit", "Reach Legend tier", False),
]

for i, (icon, name, desc, unlocked) in enumerate(badges):
    with badge_cols[i % 4]:
        if unlocked:
            st.markdown(f"### {icon}")
            st.markdown(f"**{name}**")
            st.caption(desc)
            st.caption("✅ Unlocked")
        else:
            st.markdown(f"### 🔒")
            st.markdown(f"*{name}*")
            st.caption(desc)
            st.caption("🔒 Locked")
        st.markdown("")
