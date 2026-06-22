def calculate_ats_score(extracted_skills):
    """
    Computes an ATS score based on matching skills against target profile criteria.
    """
    # Industry benchmark target skills for Full Stack / Web Developer roles
    target_keywords = {
        'html': 10,
        'css': 10,
        'javascript': 20,
        'react': 20,
        'sql': 15,
        'node.js': 15,
        'git': 10
    }
    
    total_target_score = sum(target_keywords.values())
    earned_score = 0
    
    extracted_lower = [s.lower() for s in extracted_skills]
    matched = []
    missing = []
    
    for skill, weight in target_keywords.items():
        if skill in extracted_lower:
            earned_score += weight
            matched.append(skill.upper())
        else:
            # Handle variations (e.g., 'Java' vs 'JavaScript')
            if skill == 'javascript' and 'js' in extracted_lower:
                earned_score += weight
                matched.append('JAVASCRIPT')
            else:
                missing.append(skill.capitalize())
                
    # Normalize score out of 100 with a base score for basic format validation (e.g. 50%)
    ats_score = int((earned_score / total_target_score) * 50) + 50
    
    # Cap score at 100
    ats_score = min(ats_score, 100)
    
    return {
        'ats_score': ats_score,
        'matched_skills': matched,
        'missing_skills': missing,
        'suggestions': [
            "Incorporate structural keywords like 'Agile methodology' or 'SDLC' to pass recruiter filters.",
            "Use active action verbs (e.g. 'Engineered', 'Optimized') at the beginning of bullet points.",
            f"Close the skill gap by acquiring missing target skills: {', '.join(missing)}" if missing else "Excellent skill alignment."
        ]
    }
