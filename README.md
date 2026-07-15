# Builder Quest

A gamified career development platform for AWS employees. Grow your career by stretching yourself AND by helping others grow.

## Concept

- **Post aspirations**: "I want to relocate to the US", "I want to learn ML", "I want to present at re:Invent"
- **Register experience**: "I've relocated internationally", "I've built ML pipelines", "I've spoken at re:Invent"
- **Get matched**: The system connects seekers with experienced helpers
- **Earn points**: Both seekers (for growth actions) and helpers (for giving back) earn XP

## Running Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```
builder-quest/
├── app.py                 # Main Streamlit app entry point
├── pages/
│   ├── 1_🎯_My_Quest.py   # Personal aspirations & progress
│   ├── 2_🤝_Help_Board.py # Browse & respond to help requests
│   ├── 3_🏆_Points.py     # XP dashboard & badges
│   └── 4_👤_Profile.py    # Your experience & settings
├── data/
│   └── mock_data.py       # Sample data for demo
├── utils/
│   ├── matching.py        # Matching algorithm
│   └── points.py          # Points/XP calculation
├── requirements.txt
└── README.md
```

## Future Hosting

For production: ECS/Fargate behind Midway auth, DynamoDB for persistence.
