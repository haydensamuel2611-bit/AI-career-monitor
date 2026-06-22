import re

def parse_resume(file_path):
    """
    Simulates AI extraction of resume content.
    In production, you would integrate a parser like PyPDF2, pdfplumber, 
    or an LLM service (e.g. Google Gemini API) to read and parse the file.
    """
    # Simple regex mock parser
    parsed_info = {
        'name': 'Student',
        'email': 'student@university.edu',
        'education': 'B.Tech in Computer Science and Engineering',
        'skills': ['HTML', 'CSS', 'Java', 'Python'],
        'projects': [
            'E-Commerce Web App (HTML, CSS, JS)',
            'IoT Weather Station (Python)'
        ],
        'experience': 'Web Development Intern (3 Months)'
    }
    
    try:
        # Mocking file parsing
        with open(file_path, 'rb') as f:
            content = f.read().decode('utf-8', errors='ignore')
            
        # Try to find email
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', content)
        if email_match:
            parsed_info['email'] = email_match.group(0)
            
        # Look for typical skill keywords
        known_skills = ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js', 'Python', 'Java', 'SQL', 'Git', 'C++', 'Docker']
        extracted_skills = []
        for skill in known_skills:
            if re.search(rf'\b{skill}\b', content, re.IGNORECASE):
                extracted_skills.append(skill)
        
        if extracted_skills:
            parsed_info['skills'] = extracted_skills
            
    except Exception as e:
        print(f"File reading omitted in mockup execution: {e}")
        
    return parsed_info
