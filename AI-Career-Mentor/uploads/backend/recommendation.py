def recommend_jobs(user_skills):
    """
    Compares user skills against standard role profiles to recommend matches.
    """
    job_templates = [
        {
            'title': 'Frontend Developer',
            'company': 'Fintech Corp',
            'required_skills': ['HTML', 'CSS', 'JavaScript', 'React'],
            'location': 'Remote / Bangalore'
        },
        {
            'title': 'Java Developer',
            'company': 'Apex Systems',
            'required_skills': ['Java', 'SQL', 'Git'],
            'location': 'Hybrid / Mumbai'
        },
        {
            'title': 'Full Stack Intern',
            'company': 'SaaS Labs',
            'required_skills': ['HTML', 'CSS', 'JavaScript', 'Node.js', 'SQL'],
            'location': 'Office / Pune'
        },
        {
            'title': 'Python Developer',
            'company': 'ByteDance Corp',
            'required_skills': ['Python', 'SQL', 'Git'],
            'location': 'Remote / Noida'
        }
    ]
    
    recommendations = []
    user_skills_lower = [s.lower() for s in user_skills]
    
    for job in job_templates:
        req_skills = job['required_skills']
        match_count = 0
        
        for skill in req_skills:
            if skill.lower() in user_skills_lower:
                match_count += 1
            # Simple keyword matching variants
            elif skill.lower() == 'javascript' and 'js' in user_skills_lower:
                match_count += 1
                
        match_percentage = int((match_count / len(req_skills)) * 100) if req_skills else 0
        
        # We only recommend jobs with at least 50% matching criteria
        if match_percentage >= 50:
            recommendations.append({
                'title': job['title'],
                'company': job['company'],
                'match_percentage': match_percentage,
                'location': job['location'],
                'required_skills': req_skills
            })
            
    # Sort recommendations by match percentage descending
    recommendations.sort(key=lambda x: x['match_percentage'], reverse=True)
    return recommendations
