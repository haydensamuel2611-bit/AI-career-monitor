-- CREATE DATABASE FOR AI CAREER MENTOR PLATFORM
CREATE DATABASE IF NOT EXISTS careermentor;
USE careermentor;

-- 1. Students / Users Table
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Resumes Table
CREATE TABLE IF NOT EXISTS resumes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    file_path VARCHAR(255) NOT NULL,
    ats_score INT DEFAULT 0,
    extracted_text TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- 3. Extracted Skills Table
CREATE TABLE IF NOT EXISTS extracted_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    resume_id INT NOT NULL,
    skill_name VARCHAR(50) NOT NULL,
    is_present BOOLEAN DEFAULT TRUE, -- TRUE if found on resume, FALSE if identified as missing gap
    FOREIGN KEY (resume_id) REFERENCES resumes(id) ON DELETE CASCADE
);

-- 4. Learning Roadmaps Table
CREATE TABLE IF NOT EXISTS learning_roadmaps (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    week_number INT NOT NULL,
    topic VARCHAR(100) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'Locked', -- 'Completed', 'In Progress', 'Locked'
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- 5. Mock Interviews Table
CREATE TABLE IF NOT EXISTS mock_interviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    round_type VARCHAR(20) NOT NULL, -- 'technical', 'hr', 'aptitude'
    duration_seconds INT DEFAULT 0,
    status VARCHAR(20) DEFAULT 'Completed', -- 'Completed', 'Terminated'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- 6. Interview Scores Table
CREATE TABLE IF NOT EXISTS interview_scores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    interview_id INT NOT NULL,
    technical_score INT DEFAULT 0,
    communication_score INT DEFAULT 0,
    answer_score INT DEFAULT 0,
    final_readiness INT DEFAULT 0,
    suggestions TEXT,
    FOREIGN KEY (interview_id) REFERENCES mock_interviews(id) ON DELETE CASCADE
);

-- 7. Recommended Job Applications Table
CREATE TABLE IF NOT EXISTS job_applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    job_title VARCHAR(100) NOT NULL,
    company VARCHAR(100) NOT NULL,
    status VARCHAR(30) DEFAULT 'Applied', -- 'Applied', 'Shortlisted', 'Rejected'
    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);
