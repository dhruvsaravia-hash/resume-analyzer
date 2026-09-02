import re
import pdfplumber

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import tkinter as tk
from tkinter import filedialog

from sentence_transformers import SentenceTransformer

print("Loading AI Model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("AI Model Loaded Successfully.")

print("--- Resume Analyzer ---")

print("Please select the resume file (PDF format) to analyze.")

def select_resume():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    
    filename = filedialog.askopenfilename(title="Select Resume", filetypes=[("PDF files", "*.pdf")])
    root.destroy()
    return filename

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

recommendations = {
    "Python": "Consider adding more Python projects or contributions to open-source Python libraries.",
    "Java": "Include Java-based projects or certifications to strengthen your Java skills.",
    "JavaScript": "Showcase your JavaScript projects, especially those using modern frameworks like React or Node.js.",
    "Git": "Highlight your experience with version control and collaboration using Git.",
    "GitHub": "Provide links to your GitHub repositories to demonstrate your coding skills.",
    "DSA": "Include examples of solving algorithmic problems or participating in coding competitions.",
    "SQL": "Showcase your experience with database management and SQL queries.",
    "MongoDB": "Highlight any projects that involve NoSQL databases like MongoDB.",
    "RestAPI": "Demonstrate your ability to design and consume RESTful APIs in your projects.",
    "C++": "Include C++ projects or contributions to open-source C++ libraries.",
    "docker": "Showcase your experience with containerization and Docker-based deployments.",
    "AWS": "Highlight any AWS certifications or projects deployed on AWS services.",
    "Machine Learning": "Include machine learning projects, Kaggle competitions, or relevant coursework.",
    "flask": "Showcase web applications built using the Flask framework.",
    "API": "Demonstrate your ability to design and consume APIs in your projects.",
    "HTML": "Include web development projects that showcase your HTML skills.",
    "CSS": "Showcase your ability to create visually appealing web pages using CSS.",
    "React": "Include React-based projects or contributions to open-source React libraries.",
    "Node.js": "Showcase your experience with server-side development using Node.js.",
    "Express.js": "Include projects that demonstrate your proficiency with Express.js for building web applications.",
    "Django": "Highlight web applications built using the Django framework.",
    "Kubernetes": "Showcase your experience with container orchestration using Kubernetes.",
    "TensorFlow": "Include machine learning projects that utilize TensorFlow for model development.",}

def get_job_description():
    root = tk.Tk()
    root.title("Job Description")
    
    label = tk.Label(root, text="Enter the job description:")
    label.pack()
    
    text_box = tk.Text(root, height=10, width=50)
    text_box.pack()
    
    job_description = []
    
    def submit():
        job_description.append(text_box.get("1.0", tk.END))
        root.destroy()
        
    button = tk.Button(root, text="Submit", command=submit)
    button.pack()
    
    root.mainloop()
    
    return job_description[0] if job_description else ""    

def extract_resume_text(filename):
    resume_text=""
    with pdfplumber.open(filename) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
        
            if text:
                resume_text += text + '\n'
            
    return resume_text    


resume_file = select_resume()
if not resume_file:
    print("No resume file selected. Exiting.")
    exit()
    
resume_text = extract_resume_text(resume_file)
job_description = get_job_description()

def calculate_nlp_similarity():
    resume_embedding = model.encode(resume_text)
    job_embedding = model.encode(job_description)
    similarity = cosine_similarity([resume_embedding], [job_embedding])[0][0]
    similarity_percentage = similarity * 100
    return similarity_percentage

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

def provide_recommendations():
    unmatched_skills = find_unmatched_skills()
    if len(unmatched_skills) == 0:
        return "Your resume matches all the required skills for the job. Great job!"
    
    recommendations_list = []
    
    for skill in unmatched_skills:
        if skill in recommendations:
            recommendations_list.append(recommendations[skill])
        else:
            recommendations_list.append(f"Consider adding more experience or projects related to {skill}.")
            
    return recommendations_list                




print(f"Job Skills: {find_job_skills()}")
print(f"Matched Skills: {find_matching_skills()}")
print(f"Unmatched Skills: {find_unmatched_skills()}")
skill_score = calculate_match_percentage()
semantic_score = calculate_nlp_similarity()
print(f"AI Semantic Similarity: {semantic_score:.2f}%")
print(f"Resume Match Percentage: {skill_score:.2f}%")
final_score = (skill_score * 0.6) + (semantic_score * 0.4)
print(f"Final Score: {final_score:.2f}%")

print("\nRecommendations:")
for recommendation in provide_recommendations():
    print("→", recommendation)