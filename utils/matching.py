"""Matching algorithm for Builder Quest - connects seekers with helpers."""

from data.mock_data import USERS


def find_matches_for_aspiration(aspiration_text: str, aspiration_category: str, seeker_id: str) -> list:
    """Find users whose experience matches a given aspiration.
    
    Simple keyword + category matching for the prototype.
    In production, this would use embeddings/semantic search via Bedrock.
    """
    matches = []
    aspiration_lower = aspiration_text.lower()
    
    # Keywords to extract from the aspiration
    keywords = [w for w in aspiration_lower.split() if len(w) > 3]
    
    for user in USERS:
        if user["id"] == seeker_id:
            continue
            
        score = 0
        matched_experiences = []
        
        for exp in user["experience"]:
            exp_lower = exp["text"].lower()
            
            # Category match
            if exp["category"] == aspiration_category:
                score += 2
            
            # Keyword matching
            keyword_hits = sum(1 for kw in keywords if kw in exp_lower)
            if keyword_hits > 0:
                score += keyword_hits * 3
                matched_experiences.append(exp["text"])
        
        if score > 0:
            matches.append({
                "user": user,
                "score": score,
                "matched_experiences": matched_experiences,
            })
    
    # Sort by score descending
    matches.sort(key=lambda x: x["score"], reverse=True)
    return matches


def find_help_matches(help_request: dict) -> list:
    """Find users who could help with a specific help request."""
    return find_matches_for_aspiration(
        help_request["title"] + " " + help_request["description"],
        help_request["category"],
        help_request["seeker_id"],
    )
