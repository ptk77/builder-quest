"""Mock data for Builder Quest demo."""

USERS = [
    {
        "id": "khpeter",
        "name": "Peter Khalil",
        "role": "Senior ProServe Sales Manager",
        "location": "UK",
        "level": "L7",
        "xp": 1250,
        "tier": "Pathfinder",
        "aspirations": [
            {"id": "a1", "text": "Present at re:Invent 2027", "category": "Visibility", "status": "active"},
            {"id": "a2", "text": "Build an AI/ML solution end-to-end", "category": "Technical", "status": "active"},
        ],
        "experience": [
            {"id": "e1", "text": "International relocation (DE → UK)", "category": "Career"},
            {"id": "e2", "text": "Led $10M+ deals in public sector", "category": "Sales"},
            {"id": "e3", "text": "Built automation tooling with Python", "category": "Technical"},
        ],
    },
    {
        "id": "sarahj",
        "name": "Sarah Johnson",
        "role": "Solutions Architect",
        "location": "US - Seattle",
        "level": "L6",
        "xp": 2100,
        "tier": "Trailblazer",
        "aspirations": [
            {"id": "a3", "text": "Transition into a people manager role", "category": "Leadership", "status": "active"},
            {"id": "a4", "text": "Work on a G2G engagement in EMEA", "category": "Career", "status": "active"},
        ],
        "experience": [
            {"id": "e4", "text": "Presented at re:Invent (2024, 2025)", "category": "Visibility"},
            {"id": "e5", "text": "Built ML pipelines on SageMaker", "category": "Technical"},
            {"id": "e6", "text": "Mentored 5+ early-career SAs", "category": "Leadership"},
        ],
    },
    {
        "id": "marcot",
        "name": "Marco Torres",
        "role": "Cloud Support Engineer",
        "location": "US - Virginia",
        "level": "L4",
        "xp": 680,
        "tier": "Explorer",
        "aspirations": [
            {"id": "a5", "text": "Move into Solutions Architecture", "category": "Career", "status": "active"},
            {"id": "a6", "text": "Get AWS ML Specialty certification", "category": "Technical", "status": "completed"},
        ],
        "experience": [
            {"id": "e7", "text": "Deep networking & DNS troubleshooting", "category": "Technical"},
            {"id": "e8", "text": "Passed 5 AWS certifications in 1 year", "category": "Technical"},
        ],
    },
    {
        "id": "priyak",
        "name": "Priya Kumar",
        "role": "ProServe Consultant",
        "location": "India",
        "level": "L5",
        "xp": 1580,
        "tier": "Pathfinder",
        "aspirations": [
            {"id": "a7", "text": "Relocate to the US", "category": "Career", "status": "active"},
            {"id": "a8", "text": "Lead an engagement independently", "category": "Leadership", "status": "active"},
        ],
        "experience": [
            {"id": "e9", "text": "Delivered 8 ProServe engagements", "category": "Delivery"},
            {"id": "e10", "text": "Built serverless architectures for finance sector", "category": "Technical"},
            {"id": "e11", "text": "Ran team knowledge-sharing sessions", "category": "Leadership"},
        ],
    },
    {
        "id": "jamesl",
        "name": "James Liu",
        "role": "Senior TAM",
        "location": "Australia",
        "level": "L6",
        "xp": 1920,
        "tier": "Trailblazer",
        "aspirations": [
            {"id": "a9", "text": "Write a blog post for AWS Blog", "category": "Visibility", "status": "active"},
            {"id": "a10", "text": "Move into ProServe Sales", "category": "Career", "status": "active"},
        ],
        "experience": [
            {"id": "e12", "text": "Relocated from Canada to Australia", "category": "Career"},
            {"id": "e13", "text": "Managed portfolio of 15 enterprise accounts", "category": "Sales"},
            {"id": "e14", "text": "Published 3 internal Wiki articles on ECS best practices", "category": "Visibility"},
        ],
    },
]

HELP_REQUESTS = [
    {
        "id": "h1",
        "seeker_id": "khpeter",
        "title": "Looking for re:Invent speaker coaching",
        "description": "I want to submit a talk for re:Invent 2027. Looking for someone who's been through the process and can help with abstract writing and presentation prep.",
        "category": "Visibility",
        "status": "open",
        "responses": 1,
    },
    {
        "id": "h2",
        "seeker_id": "priyak",
        "title": "Advice on US relocation process",
        "description": "I'm exploring relocating from India to the US. Would love to connect with someone who's done an international transfer and can share the process, timeline, and tips.",
        "category": "Career",
        "status": "open",
        "responses": 2,
    },
    {
        "id": "h3",
        "seeker_id": "marcot",
        "title": "SA interview prep & role transition tips",
        "description": "I'm a CSE looking to move into SA. Would appreciate mock interviews, resume tips, or just a chat about what the role is really like day-to-day.",
        "category": "Career",
        "status": "open",
        "responses": 0,
    },
    {
        "id": "h4",
        "seeker_id": "sarahj",
        "title": "First-time people manager guidance",
        "description": "Thinking about the manager path. Want to hear from folks who made the IC→manager transition — what surprised you, what you wish you'd known.",
        "category": "Leadership",
        "status": "open",
        "responses": 3,
    },
    {
        "id": "h5",
        "seeker_id": "jamesl",
        "title": "How to break into ProServe Sales from TAM",
        "description": "I've been a TAM for 4 years managing enterprise accounts. Interested in moving to ProServe Sales. Looking for someone who's made a similar move.",
        "category": "Career",
        "status": "open",
        "responses": 0,
    },
]

POINT_ACTIONS = [
    {"action": "Post an aspiration", "xp": 50},
    {"action": "Complete a milestone", "xp": 200},
    {"action": "Respond to a help request", "xp": 100},
    {"action": "Have a mentoring session", "xp": 150},
    {"action": "Get positive feedback from seeker", "xp": 75},
    {"action": "Register new experience", "xp": 30},
    {"action": "Update progress on aspiration", "xp": 25},
]

TIERS = [
    {"name": "Explorer", "min_xp": 0, "icon": "🌱"},
    {"name": "Pathfinder", "min_xp": 1000, "icon": "🧭"},
    {"name": "Trailblazer", "min_xp": 1750, "icon": "🔥"},
    {"name": "Guide", "min_xp": 3000, "icon": "⭐"},
    {"name": "Legend", "min_xp": 5000, "icon": "🏔️"},
]

CATEGORIES = [
    "Technical",
    "Leadership",
    "Career",
    "Visibility",
    "Delivery",
    "Sales",
    "Well-being",
]
