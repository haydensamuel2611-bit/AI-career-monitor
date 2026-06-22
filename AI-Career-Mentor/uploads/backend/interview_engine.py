import uuid

class InterviewEngine:
    def __init__(self):
        self.sessions = {}
        self.total_questions = 3
        self.questions = {
            'technical': [
                "Explain the difference between 'let', 'const', and 'var' in JavaScript.",
                "What is React's Virtual DOM, and how does it optimize page rendering speed?",
                "What is a Database Index, and how does it speed up queries? Are there disadvantages?"
            ],
            'hr': [
                "Tell me about yourself, your academic background, and your career goals.",
                "Describe a situation where you faced conflict in a team project. How did you resolve it?",
                "Why do you want to join our organization, and what value will you bring?"
            ]
        }

    def init_session(self, round_type):
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            'type': round_type if round_type in self.questions else 'technical',
            'current_step': 0,
            'responses': []
        }
        return session_id

    def get_next_question(self, session_id):
        session = self.sessions.get(session_id)
        if not session:
            return None
            
        step = session['current_step']
        q_list = self.questions[session['type']]
        
        if step < len(q_list):
            question = q_list[step]
            return question
        return None

    def save_response(self, session_id, answer):
        session = self.sessions.get(session_id)
        if session:
            q_list = self.questions[session['type']]
            step = session['current_step']
            
            if step < len(q_list):
                session['responses'].append({
                    'question': q_list[step],
                    'answer': answer
                })
                session['current_step'] += 1

    def get_current_step(self, session_id):
        session = self.sessions.get(session_id)
        return session['current_step'] if session else 0

    def get_session_type(self, session_id):
        session = self.sessions.get(session_id)
        return session['type'] if session else 'technical'

    def get_session_responses(self, session_id):
        session = self.sessions.get(session_id)
        return session['responses'] if session else []
