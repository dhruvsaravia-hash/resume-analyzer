import re

import pdfplumber

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("--- Resume Analyzer ---")
skills = [
    "Python",
    "Java",
    "JavaScript",
    "Git",
    "GitHub",
    "DSA",
    "SQL",
    "MongoDB",
    "RestAPI",
    "C++",
    "docker",
    "AWS",
    "Machine Learning",
    "flask", 
    "API",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Express.js",
    "Django",
    "Kubernetes",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "Natural Language Processing",
    "Computer Vision",
    "Deep Learning",
]

skill_aliases = {
    "Python": ["Python", "python"],
    "API": ["API", "api"],
    "DSA": ["DSA", "dsa", "Data Structures and Algorithms", "Data Structures"],
    "Machine Learning": ["Machine Learning", "machine learning", "ML"],
    "Flask": ["flask", "Flask", "Flask Framework"],
    "data structures": ["data structures", "Data Structures"],
}

def extract_resume_text(filename):
    resume_text=""
    with pdfplumber.open(filename) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
        
            if text:
                resume_text += text + '\n'
            
    return resume_text    

resume_text = extract_resume_text("Dhruv resume.pdf")
job_description = input("Enter the job description: ")

def calculate_nlp_similarity():
    vectorizer = TfidfVectorizer()
    documents = [resume_text, job_description]
    vectors = vectorizer.fit_transform(documents)
    similarity = cosine_similarity(vectors[0], vectors[1])
    return similarity[0][0]*100

def skill_found(skill, text):
    aliases = skill_aliases.get(skill, [skill])
    for alias in aliases:
        pattern = r'\b' + re.escape(alias) + r'\b'
        if re.search(pattern, text, re.IGNORECASE):
            return True
    return False

def find_job_skills():
    
    job_skills = []     
    for skill in skills:    
        if skill_found(skill, job_description):
            job_skills.append(skill)
    return job_skills        

def find_matching_skills():        
    matched_skills = []

    for skill in skills:
        if skill_found(skill, job_description) and skill_found(skill, resume_text):
            matched_skills.append(skill)
        
    return matched_skills         

def find_unmatched_skills():
    
    unmatched_skills = []

    for skill in skills:
        if skill_found(skill, job_description) and not skill_found(skill, resume_text):
            unmatched_skills.append(skill)

    return unmatched_skills       
    
    
def calculate_match_percentage():
    
    
    match = find_matching_skills()
    find = find_job_skills()  
    

    if len(find)==0:
        print("no job found")
        return 0 
    match_percentage = ((len(match) / len(find)) * 100)
    return match_percentage
    

print(f"Job Skills: {find_job_skills()}")
print(f"Matched Skills: {find_matching_skills()}")
print(f"Unmatched Skills: {find_unmatched_skills()}")
print(f"NLP Similarity: {calculate_nlp_similarity():.2f}%")
print(f"Resume Match Percentage: {calculate_match_percentage():.2f}%")