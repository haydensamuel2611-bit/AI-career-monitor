def evaluate_session(responses, session_type):
    """
    Evaluates responses from an interview session.
    In production, this would send responses to an LLM endpoint (like Gemini Pro)
    to perform semantic analysis, grading logic, and return feedback metrics.
    """
    # Dynamic mock calculations based on response lengths
    ans_score = 75
    comm_score = 80
    tech_score = 78 if session_type == 'technical' else 82
    
    total_words = 0
    for resp in responses:
        total_words += len(resp.get('answer', '').split())
        
    # Reward longer, detailed answers up to a benchmark limit
    if total_words > 120:
        ans_score += 10
        comm_score += 8
    elif total_words > 60:
        ans_score += 5
        comm_score += 3
        
    # Cap scores at 100
    ans_score = min(ans_score, 100)
    comm_score = min(comm_score, 100)
    tech_score = min(tech_score, 100)
    
    # Calculate overall readiness
    readiness_percentage = int((ans_score + comm_score + tech_score) / 3)
    
    return {
        'round_type': session_type,
        'answer_score': ans_score,
        'communication_score': comm_score,
        'technical_score': tech_score,
        'placement_readiness': readiness_percentage,
        'suggestions': [
            "Structure answers using the STAR method (Situation, Task, Action, Result) for behavioral answers.",
            "Use industry standard terminology instead of generic descriptors.",
            "Elaborate on core engineering constraints (e.g. time/space complexity) when speaking about database design."
        ]
    }
