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
    "data structures",
    "flask", 
    "API"
]

resume = input("please enter your resume: ")

job_description = "We need someone with Python, Java, Git, Flask, API"

def find_resume_skills():
    
    print("Resume Skills: ")
    for skill in skills:
        if skill.lower() in resume.lower():
            print(skill)

def find_job_skills():
    
    job_skills = []
    print("Job Description: ")     
    for skill in skills:    
        if skill.lower() in job_description.lower():   
            print(skill) 
            job_skills.append(skill)
    return job_skills        

def find_matching_skills():        
    matched_skills = []

    for skill in skills:
        if skill.lower() in resume.lower() and skill.lower() in job_description.lower():
            matched_skills.append(skill)
        
    return matched_skills         

def find_unmatched_skills():
    
    unmatched_skills = []

    for skill in skills:
        if skill.lower() in job_description.lower() and skill.lower() not in resume.lower():
            unmatched_skills.append(skill)

    return unmatched_skills       
    
    
def calculate_match_percentage():
    
    
    match = find_matching_skills()
    find = find_job_skills()  
    
    print(match)
    print(find)
    if len(find)==0:
        print("no job found")
        return 0 
    match_percentage = ((len(match) / len(find)) * 100)    
    print(f"Your resume is {match_percentage} % in favour of job description.")
    
find_resume_skills()
find_job_skills()    
find_matching_skills()
find_unmatched_skills()    
calculate_match_percentage()    