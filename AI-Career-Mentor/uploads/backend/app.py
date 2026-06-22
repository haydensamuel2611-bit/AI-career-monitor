import os
from flask import Flask, request, jsonify
from resume_parser import parse_resume
from ats_calculator import calculate_ats_score
from recommendation import recommend_jobs
from interview_engine import InterviewEngine
from evaluation import evaluate_session

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), '../uploads/resumes')

# Ensure uploads directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize global interview engine state
interview_coach = InterviewEngine()

@app.route('/api/upload', methods=['POST'])
def upload_resume():
    """
    Endpoint to upload a PDF resume, trigger AI parsing,
    calculate ATS score, and find missing skill gaps.
    """
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in the request'}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    if file:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)
        
        # 1. Parse Resume using AI logic
        parsed_data = parse_resume(file_path)
        
        # 2. Calculate ATS Score
        ats_data = calculate_ats_score(parsed_data['skills'])
        
        return jsonify({
            'message': 'Resume parsed successfully',
            'extracted_info': parsed_data,
            'ats_analysis': ats_data
        }), 200

@app.route('/api/roadmap', methods=['GET'])
def get_roadmap():
    """
    Endpoint to retrieve weekly learning roadmaps based on missing target skills.
    """
    missing_skills = request.args.getlist('skills')
    if not missing_skills:
        missing_skills = ['React', 'SQL', 'Node.js']  # Default fallback mockup
        
    # Standard roadmap generation based on gaps
    roadmap = []
    for index, skill in enumerate(missing_skills):
        roadmap.append({
            'week': f'Week {index + 1}',
            'topic': skill,
            'description': f'Complete learning module for {skill} including standard implementations and mini exercises.'
        })
    roadmap.append({
        'week': f'Week {len(missing_skills) + 1}',
        'topic': 'Mini Portfolio Project',
        'description': 'Combine all newly acquired skills into a single deployed portfolio application.'
    })
    
    return jsonify({'roadmap': roadmap})

@app.route('/api/jobs', methods=['GET'])
def get_job_recommendations():
    """
    Endpoint to retrieve job recommendations matching extracted skills.
    """
    user_skills = request.args.getlist('skills')
    if not user_skills:
        user_skills = ['HTML', 'CSS', 'Java', 'Python']  # Default fallback
        
    jobs = recommend_jobs(user_skills)
    return jsonify({'recommendations': jobs})

@app.route('/api/interview/start', methods=['POST'])
def start_interview():
    """
    Endpoint to initialize a new interview round (Technical / HR).
    """
    data = request.json or {}
    round_type = data.get('type', 'technical')
    
    session_id = interview_coach.init_session(round_type)
    first_question = interview_coach.get_next_question(session_id)
    
    return jsonify({
        'session_id': session_id,
        'question': first_question,
        'step': 1,
        'total_questions': interview_coach.total_questions
    })

@app.route('/api/interview/answer', methods=['POST'])
def submit_answer():
    """
    Endpoint to process student answer, submit it to the LLM agent, 
    and fetch the next interview question.
    """
    data = request.json or {}
    session_id = data.get('session_id')
    answer = data.get('answer')
    
    if not session_id or not answer:
        return jsonify({'error': 'Missing session_id or answer'}), 400
        
    # Store response in session
    interview_coach.save_response(session_id, answer)
    
    next_question = interview_coach.get_next_question(session_id)
    is_finished = next_question is None
    
    return jsonify({
        'next_question': next_question,
        'is_finished': is_finished,
        'step': interview_coach.get_current_step(session_id),
        'total_questions': interview_coach.total_questions
    })

@app.route('/api/interview/evaluate', methods=['POST'])
def evaluate_interview():
    """
    Endpoint to run final LLM evaluation once the interview finishes.
    """
    data = request.json or {}
    session_id = data.get('session_id')
    
    if not session_id:
        return jsonify({'error': 'Missing session_id'}), 400
        
    responses = interview_coach.get_session_responses(session_id)
    evaluation_result = evaluate_session(responses, interview_coach.get_session_type(session_id))
    
    return jsonify(evaluation_result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
