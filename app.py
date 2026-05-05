from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Learning resources database
RESOURCES = {
    "python": {
        "beginner": [
            {"title": "Python for Everybody (Coursera)", "type": "Course", "link": "https://www.coursera.org/specializations/python"},
            {"title": "Automate the Boring Stuff with Python", "type": "Book/Free", "link": "https://automatetheboringstuff.com"},
            {"title": "Python Crash Course - YouTube", "type": "Video", "link": "https://youtube.com"},
        ],
        "intermediate": [
            {"title": "Python OOP - Corey Schafer", "type": "Video", "link": "https://youtube.com"},
            {"title": "Real Python Tutorials", "type": "Website", "link": "https://realpython.com"},
        ]
    },
    "web_development": {
        "beginner": [
            {"title": "The Odin Project", "type": "Free Course", "link": "https://www.theodinproject.com"},
            {"title": "freeCodeCamp - Responsive Web Design", "type": "Free Course", "link": "https://www.freecodecamp.org"},
            {"title": "HTML & CSS Full Course - Bro Code", "type": "Video", "link": "https://youtube.com"},
        ],
        "intermediate": [
            {"title": "JavaScript: The Good Parts", "type": "Book", "link": "https://www.oreilly.com"},
            {"title": "Full Stack Open - University of Helsinki", "type": "Free Course", "link": "https://fullstackopen.com"},
        ]
    },
    "data_science": {
        "beginner": [
            {"title": "IBM Data Science Professional Certificate", "type": "Course", "link": "https://www.coursera.org"},
            {"title": "Kaggle Learn - Free Micro-Courses", "type": "Free", "link": "https://www.kaggle.com/learn"},
            {"title": "Statistics for Data Science - YouTube", "type": "Video", "link": "https://youtube.com"},
        ],
        "intermediate": [
            {"title": "Hands-On Machine Learning (Aurelien Geron)", "type": "Book", "link": "https://www.oreilly.com"},
            {"title": "Fast.ai - Practical Deep Learning", "type": "Free Course", "link": "https://www.fast.ai"},
        ]
    },
    "machine_learning": {
        "beginner": [
            {"title": "Machine Learning by Andrew Ng (Coursera)", "type": "Course", "link": "https://www.coursera.org"},
            {"title": "Google ML Crash Course", "type": "Free", "link": "https://developers.google.com/machine-learning/crash-course"},
        ],
        "intermediate": [
            {"title": "Deep Learning Specialization - deeplearning.ai", "type": "Course", "link": "https://www.deeplearning.ai"},
            {"title": "PyTorch Official Tutorials", "type": "Docs", "link": "https://pytorch.org/tutorials"},
        ]
    },
    "devops": {
        "beginner": [
            {"title": "Docker Getting Started", "type": "Docs", "link": "https://docs.docker.com"},
            {"title": "Linux Command Line Basics - YouTube", "type": "Video", "link": "https://youtube.com"},
        ],
        "intermediate": [
            {"title": "Kubernetes Official Tutorials", "type": "Docs", "link": "https://kubernetes.io/docs/tutorials"},
            {"title": "AWS Cloud Practitioner Essentials", "type": "Course", "link": "https://aws.amazon.com/training"},
        ]
    }
}


def generate_learning_path(name, skills, goal, experience, hours_per_day, timeline):
    """Generate a personalized learning path based on user inputs."""
    
    path = {
        "user_name": name,
        "goal": goal,
        "experience": experience,
        "estimated_completion": timeline,
        "daily_commitment": f"{hours_per_day} hours/day",
        "phases": []
    }

    level = "beginner" if experience in ["no_experience", "beginner"] else "intermediate"

    # Phase 1: Foundation
    phase1 = {
        "phase_number": 1,
        "title": "Foundation & Basics",
        "duration": "2-4 weeks",
        "description": "Build your core fundamentals",
        "topics": [],
        "resources": [],
        "projects": ["Build a simple calculator", "Create a to-do list app"]
    }

    # Phase 2: Core Skills
    phase2 = {
        "phase_number": 2,
        "title": "Core Skill Development",
        "duration": "4-8 weeks",
        "description": "Develop skills specific to your goal",
        "topics": [],
        "resources": [],
        "projects": ["Build a portfolio project", "Contribute to open source"]
    }

    # Phase 3: Advanced & Specialization
    phase3 = {
        "phase_number": 3,
        "title": "Advanced Topics & Projects",
        "duration": "4-8 weeks",
        "description": "Master advanced concepts and build real projects",
        "topics": [],
        "resources": [],
        "projects": ["Build a full project for your resume", "Deploy a live application"]
    }

    # Phase 4: Job Prep
    phase4 = {
        "phase_number": 4,
        "title": "Job Preparation & Portfolio",
        "duration": "2-4 weeks",
        "description": "Prepare for interviews and build your portfolio",
        "topics": ["DSA basics", "System Design", "Resume building", "Mock interviews"],
        "resources": [
            {"title": "LeetCode - Practice Problems", "type": "Practice", "link": "https://leetcode.com"},
            {"title": "GeeksforGeeks", "type": "Website", "link": "https://www.geeksforgeeks.org"},
            {"title": "Pramp - Mock Interviews", "type": "Free Tool", "link": "https://www.pramp.com"},
        ],
        "projects": ["Polish your GitHub profile", "Create a personal portfolio website"]
    }

    # Customize based on goal
    goal_lower = goal.lower()

    if "web" in goal_lower or "frontend" in goal_lower or "fullstack" in goal_lower or "full stack" in goal_lower:
        phase1["topics"] = ["HTML5 & CSS3", "Basic JavaScript", "Responsive Design"]
        phase1["resources"] = RESOURCES["web_development"][level]
        phase2["topics"] = ["JavaScript ES6+", "React.js / Vue.js", "REST APIs"]
        phase2["resources"] = RESOURCES["web_development"].get("intermediate", [])
        phase3["topics"] = ["Node.js & Express", "Databases (SQL/MongoDB)", "Deployment (Heroku/Vercel)"]
        phase3["resources"] = RESOURCES["python"].get("intermediate", [])

    elif "data science" in goal_lower or "data analyst" in goal_lower:
        phase1["topics"] = ["Python basics", "NumPy & Pandas", "Data visualization (Matplotlib/Seaborn)"]
        phase1["resources"] = RESOURCES["data_science"][level]
        phase2["topics"] = ["Statistics & Probability", "SQL for Data Analysis", "Exploratory Data Analysis"]
        phase2["resources"] = RESOURCES["data_science"].get("intermediate", [])
        phase3["topics"] = ["Machine Learning basics", "Feature Engineering", "Real-world datasets (Kaggle)"]
        phase3["resources"] = RESOURCES["machine_learning"].get("beginner", [])

    elif "machine learning" in goal_lower or "ml" in goal_lower or "ai" in goal_lower:
        phase1["topics"] = ["Python", "NumPy, Pandas, Matplotlib", "Linear Algebra & Statistics basics"]
        phase1["resources"] = RESOURCES["machine_learning"][level]
        phase2["topics"] = ["Supervised & Unsupervised Learning", "Scikit-learn", "Model Evaluation"]
        phase2["resources"] = RESOURCES["machine_learning"].get("intermediate", [])
        phase3["topics"] = ["Deep Learning", "TensorFlow / PyTorch", "NLP / Computer Vision"]
        phase3["resources"] = RESOURCES["data_science"].get("intermediate", [])

    elif "devops" in goal_lower or "cloud" in goal_lower:
        phase1["topics"] = ["Linux & Command Line", "Git & GitHub", "Networking basics"]
        phase1["resources"] = RESOURCES["devops"][level]
        phase2["topics"] = ["Docker & Containers", "CI/CD Pipelines", "Cloud (AWS/Azure/GCP)"]
        phase2["resources"] = RESOURCES["devops"].get("intermediate", [])
        phase3["topics"] = ["Kubernetes", "Infrastructure as Code (Terraform)", "Monitoring & Logging"]
        phase3["resources"] = RESOURCES["python"].get("intermediate", [])

    elif "python" in goal_lower or "backend" in goal_lower:
        phase1["topics"] = ["Python fundamentals", "OOP in Python", "File handling & exceptions"]
        phase1["resources"] = RESOURCES["python"][level]
        phase2["topics"] = ["Flask / Django", "REST API development", "Database integration (SQLite/PostgreSQL)"]
        phase2["resources"] = RESOURCES["python"].get("intermediate", [])
        phase3["topics"] = ["Authentication & Security", "Testing", "Docker & Deployment"]
        phase3["resources"] = RESOURCES["web_development"].get("intermediate", [])

    else:
        # Default path
        phase1["topics"] = ["Programming fundamentals", "Python basics", "Problem solving"]
        phase1["resources"] = RESOURCES["python"][level]
        phase2["topics"] = ["Data Structures & Algorithms", "OOP concepts", "Version control (Git)"]
        phase2["resources"] = RESOURCES["web_development"][level]
        phase3["topics"] = ["Build real projects", "APIs & databases", "Deployment"]
        phase3["resources"] = RESOURCES["data_science"].get("beginner", [])

    # Add weekly hours info
    weekly_hours = int(hours_per_day) * 7
    path["weekly_commitment"] = f"{weekly_hours} hours/week"

    path["phases"] = [phase1, phase2, phase3, phase4]

    # Add tips
    path["tips"] = [
        "Consistency beats intensity — study daily even if for 30 mins",
        "Build projects as you learn, don't just watch tutorials",
        "Join communities like Discord servers, Reddit r/learnprogramming",
        "Document your learning journey on LinkedIn or a blog",
        "Don't skip the basics — strong foundations matter most"
    ]

    return path


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()

    name = data.get('name', 'Learner')
    skills = data.get('skills', [])
    goal = data.get('goal', '')
    experience = data.get('experience', 'beginner')
    hours_per_day = data.get('hours_per_day', '2')
    timeline = data.get('timeline', '3 months')

    if not goal:
        return jsonify({"error": "Please enter your learning goal"}), 400

    learning_path = generate_learning_path(name, skills, goal, experience, hours_per_day, timeline)

    return jsonify(learning_path)


if __name__ == '__main__':
    app.run(debug=True)
