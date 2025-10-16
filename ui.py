import streamlit as st
import plotly.graph_objects as go
from typing import Dict, List, Any
from dataclasses import dataclass
import random

# Custom CSS for enhanced UI with better color contrast


def set_custom_style():
    st.markdown("""
    <style>
    /* Main background with better contrast */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.98);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        margin: 10px;
        padding: 20px;
        border: 1px solid #e1e5e9;
    }
    
    /* Main content area */
    .main .block-container {
        background: rgba(255, 255, 255, 0.98);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 30px;
        margin: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid #e1e5e9;
    }
    
    /* Headers with better contrast */
    h1, h2, h3 {
        color: #2c3e50;
        font-family: 'Arial', sans-serif;
        font-weight: 600;
    }
    
    /* Text color for better readability */
    .stMarkdown, .stText, .stWrite {
        color: #34495e !important;
    }
    
    /* Metrics styling with better contrast */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        border: 1px solid #2980b9;
    }
    
    [data-testid="stMetricValue"] {
        color: white;
        font-size: 24px !important;
        font-weight: bold;
    }
    
    [data-testid="stMetricLabel"] {
        color: white !important;
        font-weight: 600;
    }
    
    [data-testid="stMetricDelta"] {
        color: white !important;
        font-weight: 600;
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-weight: bold;
        transition: all 0.3s ease;
        border: 1px solid #229954;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
        background: linear-gradient(135deg, #229954 0%, #1e8449 100%);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #ecf0f1 0%, #bdc3c7 100%);
        border-radius: 8px;
        font-weight: bold;
        color: #2c3e50;
        border: 1px solid #bdc3c7;
    }
    
    .streamlit-expanderContent {
        background: #f8f9fa;
        border-radius: 0 0 8px 8px;
        border: 1px solid #e1e5e9;
        border-top: none;
    }
    
    /* Progress bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #27ae60 0%, #229954 100%);
    }
    
    /* Info boxes */
    .stAlert {
        border-radius: 10px;
        background: rgba(52, 152, 219, 0.1);
        border: 1px solid #3498db;
        color: #2c3e50;
    }
    
    /* Slider styling */
    .stSlider {
        color: #2c3e50;
    }
    
    /* Select box styling */
    .stSelectbox, .stMultiselect {
        color: #2c3e50;
    }
    
    /* Text input styling */
    .stTextInput input {
        color: #2c3e50;
        border: 1px solid #bdc3c7;
    }
    
    /* Make all text visible */
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: #34495e !important;
    }
    
    /* Chart container background */
    .js-plotly-plot .plotly {
        background: transparent !important;
    }
    
    </style>
    """, unsafe_allow_html=True)

# Step 1: Knowledge Representation


@dataclass
class Student:
    name: str
    skills: List[str]
    interests: List[str]
    marks: float


@dataclass
class Career:
    name: str
    required_skills: List[str]
    required_interests: List[str]
    min_marks: float
    description: str


class KnowledgeBase:
    def __init__(self):
        self.careers = self._initialize_careers()
        self.skills_hierarchy = self._initialize_skills_hierarchy()
        self.rules = self._initialize_rules()

    def _initialize_careers(self) -> Dict[str, Career]:
        return {
            "AI Engineer": Career(
                name="AI Engineer",
                required_skills=["Python", "Machine Learning",
                                 "Deep Learning", "Mathematics"],
                required_interests=["AI", "Programming", "Research"],
                min_marks=75.0,
                description="Build and deploy AI models and systems"
            ),
            "Data Scientist": Career(
                name="Data Scientist",
                required_skills=["Python", "Statistics",
                                 "Data Analysis", "Machine Learning"],
                required_interests=["Data", "Analysis", "Programming"],
                min_marks=70.0,
                description="Extract insights from data and build predictive models"
            ),
            "Web Developer": Career(
                name="Web Developer",
                required_skills=["JavaScript", "HTML/CSS", "React", "Node.js"],
                required_interests=[
                    "Web Development", "Design", "Programming"],
                min_marks=60.0,
                description="Build and maintain websites and web applications"
            ),
            "Research Scientist": Career(
                name="Research Scientist",
                required_skills=["Research Methodology",
                                 "Mathematics", "Publications"],
                required_interests=["Research", "Academia", "Innovation"],
                min_marks=85.0,
                description="Conduct research and publish papers in academic journals"
            ),
            "Cloud Architect": Career(
                name="Cloud Architect",
                required_skills=["Cloud Computing",
                                 "Networking", "Security", "Python"],
                required_interests=["Infrastructure",
                                    "Technology", "Problem Solving"],
                min_marks=70.0,
                description="Design and implement cloud solutions and infrastructure"
            ),
            "Cybersecurity Analyst": Career(
                name="Cybersecurity Analyst",
                required_skills=["Security", "Networking",
                                 "Python", "Risk Assessment"],
                required_interests=["Security",
                                    "Technology", "Problem Solving"],
                min_marks=65.0,
                description="Protect systems and networks from cyber threats"
            )
        }

    def _initialize_skills_hierarchy(self) -> Dict[str, List[str]]:
        return {
            "Programming": ["Python", "JavaScript", "Java", "C++", "Go", "Rust"],
            "Data Science": ["Statistics", "Data Analysis", "Machine Learning", "Data Visualization", "SQL"],
            "AI/ML": ["Machine Learning", "Deep Learning", "Natural Language Processing", "Computer Vision"],
            "Web Development": ["HTML/CSS", "JavaScript", "React", "Node.js", "Database", "API Development"],
            "Cloud & DevOps": ["Cloud Computing", "Docker", "Kubernetes", "CI/CD", "Networking"],
            "Cybersecurity": ["Security", "Networking", "Cryptography", "Risk Assessment"]
        }

    def _initialize_rules(self) -> List[Dict]:
        return [
            {
                "condition": lambda student, career: (
                    len(set(student.skills) & set(career.required_skills)) >= 2 and
                    student.marks >= career.min_marks
                ),
                "action": "High Recommendation"
            },
            {
                "condition": lambda student, career: (
                    len(set(student.interests) & set(career.required_interests)) >= 1 and
                    student.marks >= career.min_marks - 10
                ),
                "action": "Moderate Recommendation"
            }
        ]

# Step 2: Probabilistic Reasoning


class ProbabilisticReasoner:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.probability_tables = self._initialize_probability_tables()

    def _initialize_probability_tables(self):
        return {
            "skill_match_prob": {
                "AI Engineer": {"Python": 0.9, "Machine Learning": 0.85, "Deep Learning": 0.8, "Mathematics": 0.75},
                "Data Scientist": {"Python": 0.9, "Statistics": 0.85, "Data Analysis": 0.8, "Machine Learning": 0.75},
                "Web Developer": {"JavaScript": 0.9, "HTML/CSS": 0.85, "React": 0.8, "Node.js": 0.75},
                "Research Scientist": {"Research Methodology": 0.9, "Mathematics": 0.85, "Publications": 0.8},
                "Cloud Architect": {"Cloud Computing": 0.9, "Networking": 0.85, "Security": 0.8, "Python": 0.75},
                "Cybersecurity Analyst": {"Security": 0.9, "Networking": 0.85, "Python": 0.8, "Risk Assessment": 0.75}
            },
            "marks_probability": {
                "AI Engineer": {80: 0.9, 75: 0.8, 70: 0.6, 65: 0.4, 60: 0.2},
                "Data Scientist": {75: 0.9, 70: 0.8, 65: 0.6, 60: 0.4, 55: 0.2},
                "Web Developer": {70: 0.9, 65: 0.8, 60: 0.7, 55: 0.5, 50: 0.3},
                "Research Scientist": {85: 0.9, 80: 0.7, 75: 0.5, 70: 0.3, 65: 0.1},
                "Cloud Architect": {75: 0.9, 70: 0.8, 65: 0.6, 60: 0.4, 55: 0.2},
                "Cybersecurity Analyst": {70: 0.9, 65: 0.8, 60: 0.7, 55: 0.5, 50: 0.3}
            }
        }

    def calculate_career_probability(self, student: Student, career: Career) -> float:
        # Calculate skill match probability
        skill_match_prob = 1.0
        matched_skills = 0

        for skill in career.required_skills:
            if skill in student.skills:
                skill_prob = self.probability_tables["skill_match_prob"][career.name].get(
                    skill, 0.7)
                skill_match_prob *= skill_prob
                matched_skills += 1

        # Adjust for number of matched skills
        skill_ratio = matched_skills / len(career.required_skills)
        skill_probability = skill_match_prob * skill_ratio

        # Calculate marks probability
        marks_prob = 0.0
        for threshold, prob in self.probability_tables["marks_probability"][career.name].items():
            if student.marks >= threshold:
                marks_prob = prob
                break

        # Calculate interest match
        interest_match = len(set(student.interests) & set(
            career.required_interests)) / len(career.required_interests)

        # Combined probability (weighted average)
        final_probability = (
            0.4 * skill_probability +
            0.4 * marks_prob +
            0.2 * interest_match
        )

        return min(1.0, max(0.0, final_probability))

# Step 3: Fuzzy Logic


class FuzzyLogicSystem:
    def __init__(self):
        self.membership_functions = self._initialize_membership_functions()

    def _initialize_membership_functions(self):
        return {
            "marks": {
                "Poor": lambda x: self._trapezoid(x, 0, 0, 40, 50),
                "Average": lambda x: self._triangle(x, 40, 55, 70),
                "Good": lambda x: self._triangle(x, 60, 75, 85),
                "Excellent": lambda x: self._trapezoid(x, 75, 85, 100, 100)
            },
            "skill_match": {
                "Low": lambda x: self._trapezoid(x, 0, 0, 0.3, 0.5),
                "Medium": lambda x: self._triangle(x, 0.3, 0.5, 0.7),
                "High": lambda x: self._trapezoid(x, 0.6, 0.8, 1.0, 1.0)
            }
        }

    def _trapezoid(self, x: float, a: float, b: float, c: float, d: float) -> float:
        if x <= a:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return 1.0
        elif c < x <= d:
            return (d - x) / (d - c)
        else:
            return 0.0

    def _triangle(self, x: float, a: float, b: float, c: float) -> float:
        if x <= a:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return (c - x) / (c - b)
        else:
            return 0.0

    def calculate_fuzzy_suitability(self, student: Student, career: Career, probability: float) -> Dict[str, Any]:
        # Fuzzify inputs
        marks_membership = {}
        for category, func in self.membership_functions["marks"].items():
            marks_membership[category] = func(student.marks)

        skill_ratio = len(set(student.skills) & set(
            career.required_skills)) / len(career.required_skills)
        skill_membership = {}
        for category, func in self.membership_functions["skill_match"].items():
            skill_membership[category] = func(skill_ratio)

        # Apply fuzzy rules
        suitability_rules = [
            # Rule 1: If marks are Excellent AND skill match is High -> Suitability is Excellent
            min(marks_membership["Excellent"], skill_membership["High"]),
            # Rule 2: If marks are Good AND skill match is High -> Suitability is Very High
            min(marks_membership["Good"], skill_membership["High"]) * 0.9,
            # Rule 3: If marks are Good AND skill match is Medium -> Suitability is High
            min(marks_membership["Good"], skill_membership["Medium"]) * 0.8,
            # Rule 4: If marks are Average AND skill match is Medium -> Suitability is Medium
            min(marks_membership["Average"], skill_membership["Medium"]) * 0.6,
            # Rule 5: If marks are Poor OR skill match is Low -> Suitability is Low
            max(marks_membership["Poor"], skill_membership["Low"]) * 0.3
        ]

        # Defuzzify (take maximum of all rules)
        fuzzy_suitability = max(suitability_rules)

        # Combine with probability
        final_suitability = (fuzzy_suitability + probability) / 2

        return {
            "fuzzy_score": final_suitability,
            "category": self._get_suitability_category(final_suitability),
            "marks_evaluation": max(marks_membership, key=marks_membership.get),
            "skill_evaluation": max(skill_membership, key=skill_membership.get)
        }

    def _get_suitability_category(self, score: float) -> str:
        if score >= 0.8:
            return "🎯 Excellent Fit"
        elif score >= 0.6:
            return "👍 Good Match"
        elif score >= 0.4:
            return "⚡ Average Potential"
        else:
            return "📚 Needs Improvement"

# Step 4: AI Planning


class AIPlanner:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.learning_paths = self._initialize_learning_paths()

    def _initialize_learning_paths(self):
        return {
            "AI Engineer": [
                {"step": 1, "action": "Learn Python Programming",
                    "duration": "2 months", "priority": "High"},
                {"step": 2, "action": "Master Machine Learning Fundamentals",
                    "duration": "3 months", "priority": "High"},
                {"step": 3, "action": "Learn Deep Learning Frameworks (TensorFlow/PyTorch)",
                 "duration": "2 months", "priority": "Medium"},
                {"step": 4, "action": "Build AI Projects",
                    "duration": "1 month", "priority": "High"},
                {"step": 5, "action": "Create GitHub Portfolio",
                    "duration": "2 weeks", "priority": "Medium"},
                {"step": 6, "action": "Apply for AI Internships",
                    "duration": "1 month", "priority": "High"}
            ],
            "Data Scientist": [
                {"step": 1, "action": "Learn Python and pandas",
                    "duration": "2 months", "priority": "High"},
                {"step": 2, "action": "Master Statistics and Data Analysis",
                    "duration": "3 months", "priority": "High"},
                {"step": 3, "action": "Learn Data Visualization (Matplotlib, Seaborn)",
                 "duration": "1 month", "priority": "Medium"},
                {"step": 4, "action": "Study Machine Learning Algorithms",
                    "duration": "2 months", "priority": "High"},
                {"step": 5, "action": "Work on Real-world Data Projects",
                    "duration": "2 months", "priority": "High"},
                {"step": 6, "action": "Participate in Kaggle Competitions",
                    "duration": "1 month", "priority": "Medium"}
            ],
            "Web Developer": [
                {"step": 1, "action": "Learn HTML, CSS and JavaScript",
                    "duration": "2 months", "priority": "High"},
                {"step": 2,
                    "action": "Master Frontend Framework (React)", "duration": "2 months", "priority": "High"},
                {"step": 3,
                    "action": "Learn Backend Development (Node.js)", "duration": "2 months", "priority": "Medium"},
                {"step": 4, "action": "Study Database Management",
                    "duration": "1 month", "priority": "Medium"},
                {"step": 5, "action": "Build Full-stack Applications",
                    "duration": "2 months", "priority": "High"},
                {"step": 6, "action": "Create Portfolio Website",
                    "duration": "1 month", "priority": "High"}
            ],
            "Research Scientist": [
                {"step": 1, "action": "Learn Research Methodology",
                    "duration": "3 months", "priority": "High"},
                {"step": 2, "action": "Practice Academic Writing",
                    "duration": "2 months", "priority": "High"},
                {"step": 3, "action": "Study Advanced Mathematics",
                    "duration": "4 months", "priority": "High"},
                {"step": 4, "action": "Read and Analyze Research Papers",
                    "duration": "2 months", "priority": "Medium"},
                {"step": 5, "action": "Prepare Research Proposal",
                    "duration": "1 month", "priority": "High"},
                {"step": 6, "action": "Attend Academic Conferences",
                    "duration": "2 months", "priority": "Medium"}
            ],
            "Cloud Architect": [
                {"step": 1, "action": "Learn Cloud Computing Fundamentals",
                    "duration": "2 months", "priority": "High"},
                {"step": 2, "action": "Master AWS/Azure Services",
                    "duration": "3 months", "priority": "High"},
                {"step": 3, "action": "Study Networking and Security",
                    "duration": "2 months", "priority": "Medium"},
                {"step": 4, "action": "Learn Infrastructure as Code",
                    "duration": "2 months", "priority": "High"},
                {"step": 5, "action": "Get Cloud Certification",
                    "duration": "1 month", "priority": "Medium"},
                {"step": 6, "action": "Build Cloud Portfolio Projects",
                    "duration": "2 months", "priority": "High"}
            ],
            "Cybersecurity Analyst": [
                {"step": 1, "action": "Learn Cybersecurity Fundamentals",
                    "duration": "2 months", "priority": "High"},
                {"step": 2, "action": "Study Network Security",
                    "duration": "3 months", "priority": "High"},
                {"step": 3, "action": "Practice Ethical Hacking",
                    "duration": "2 months", "priority": "Medium"},
                {"step": 4, "action": "Learn Security Tools",
                    "duration": "2 months", "priority": "High"},
                {"step": 5, "action": "Get Security Certification",
                    "duration": "1 month", "priority": "Medium"},
                {"step": 6, "action": "Participate in CTF Challenges",
                    "duration": "2 months", "priority": "High"}
            ]
        }

    def generate_plan(self, career_name: str, student_skills: List[str]) -> Dict[str, Any]:
        if career_name not in self.learning_paths:
            return {"error": "Career not found"}

        base_plan = self.learning_paths[career_name].copy()
        career = self.kb.careers[career_name]

        # Customize plan based on existing skills
        customized_plan = []
        for step in base_plan:
            # Check if student already has relevant skills for this step
            step_skill_match = any(
                skill in student_skills for skill in career.required_skills)
            if not step_skill_match or "Learn" in step["action"]:
                customized_plan.append(step)

        return {
            "career": career_name,
            "total_steps": len(customized_plan),
            "estimated_duration": self._calculate_total_duration(customized_plan),
            "plan": customized_plan,
            "missing_skills": list(set(career.required_skills) - set(student_skills))
        }

    def _calculate_total_duration(self, plan: List[Dict]) -> str:
        total_months = 0
        for step in plan:
            duration = step["duration"]
            if "months" in duration:
                months = int(duration.split()[0])
                total_months += months
            elif "weeks" in duration:
                weeks = int(duration.split()[0])
                total_months += weeks / 4

        return f"{total_months:.1f} months"

# Main AI System


class AICareerAdvisor:
    def __init__(self):
        self.kb = KnowledgeBase()
        self.probabilistic_reasoner = ProbabilisticReasoner(self.kb)
        self.fuzzy_system = FuzzyLogicSystem()
        self.planner = AIPlanner(self.kb)

    def analyze_student(self, student: Student) -> Dict[str, Any]:
        recommendations = []

        for career_name, career in self.kb.careers.items():
            # Calculate probability
            probability = self.probabilistic_reasoner.calculate_career_probability(
                student, career)

            # Calculate fuzzy suitability
            fuzzy_result = self.fuzzy_system.calculate_fuzzy_suitability(
                student, career, probability)

            # Generate plan
            plan = self.planner.generate_plan(career_name, student.skills)

            recommendations.append({
                "career": career_name,
                "probability": probability,
                "fuzzy_suitability": fuzzy_result,
                "description": career.description,
                "plan": plan,
                "min_marks": career.min_marks,
                "required_skills": career.required_skills
            })

        # Sort by probability
        recommendations.sort(key=lambda x: x["probability"], reverse=True)

        return {
            "student": student.name,
            "recommendations": recommendations,
            "top_recommendation": recommendations[0] if recommendations else None
        }

    def get_encouragement_message(self, probability: float, career_name: str) -> str:
        if probability >= 0.8:
            return f"🎉 You have excellent potential to become a {career_name}! Keep shining!"
        elif probability >= 0.6:
            return f"🚀 You have great potential for {career_name}! With some effort, you'll excel!"
        elif probability >= 0.4:
            return f"💪 You can become a {career_name} with dedicated learning and practice!"
        else:
            return f"🌟 Build your foundation strong, and you can pursue {career_name}!"

# Streamlit App - Main function


def main():
    # Set page config FIRST and ONLY ONCE
    st.set_page_config(
        page_title="AI Career Advisor Pro",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Apply custom styles
    set_custom_style()

    # Initialize the advisor
    advisor = AICareerAdvisor()

    # Header with gradient
    st.markdown("""
    <div style="background: linear-gradient(135deg, #3498db 0%, #2980b9 100%); 
                padding: 30px; 
                border-radius: 15px; 
                margin-bottom: 30px;
                text-align: center;">
        <h1 style="color: white; margin: 0;">🤖 AI Career Advisor Pro</h1>
        <p style="color: white; font-size: 18px; margin: 10px 0 0 0;">
            Your Intelligent Career Pathfinder with AI-Powered Recommendations
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background: rgba(255, 255, 255, 0.95); padding: 20px; border-radius: 10px; margin-bottom: 20px; border: 1px solid #e1e5e9;">
    <h3 style="color: #2c3e50; margin: 0;">🎯 Discover Your Perfect Career Path</h3>
    <p style="color: #34495e; margin: 10px 0 0 0;">
    This intelligent system analyzes your skills, academic performance, and interests to recommend 
    the best career options with personalized learning plans.
    </p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar for inputs
    st.sidebar.markdown("""
    <div style="background: linear-gradient(135deg, #27ae60 0%, #229954 100%); 
                padding: 20px; 
                border-radius: 10px;
                margin-bottom: 20px;
                text-align: center;">
        <h3 style="color: white; margin: 0;">📝 Your Profile</h3>
    </div>
    """, unsafe_allow_html=True)

    # Student inputs
    name = st.sidebar.text_input("**Your Name**", "Student")

    marks = st.sidebar.slider(
        "**Your Percentage Marks (%)**",
        min_value=40.0,
        max_value=100.0,
        value=75.0,
        step=0.5,
        help="Enter your academic percentage"
    )

    # Skills selection
    all_skills = [
        "Python", "JavaScript", "Java", "C++", "Machine Learning",
        "Deep Learning", "Statistics", "Data Analysis", "HTML/CSS",
        "React", "Node.js", "Mathematics", "Research Methodology",
        "Data Visualization", "Natural Language Processing", "Cloud Computing",
        "Networking", "Security", "Docker", "Kubernetes", "SQL"
    ]

    skills = st.sidebar.multiselect(
        "**Select Your Skills**",
        all_skills,
        default=["Python"],
        help="Choose all skills you're familiar with"
    )

    # Interests selection
    interests_options = [
        "AI", "Programming", "Research", "Data", "Analysis",
        "Web Development", "Design", "Academia", "Innovation",
        "Security", "Infrastructure", "Problem Solving", "Technology"
    ]

    interests = st.sidebar.multiselect(
        "**Select Your Interests**",
        interests_options,
        default=["Programming", "AI"],
        help="Choose areas that interest you"
    )

    # Store student skills in session state for progress calculation
    st.session_state.student_skills = skills

    # Create student object
    student = Student(name=name, skills=skills,
                      interests=interests, marks=marks)

    # Analyze button
    col1, col2, col3 = st.sidebar.columns([1, 2, 1])
    with col2:
        analyze_clicked = st.button(
            "🔍 Analyze Career Options",
            use_container_width=True,
            type="primary"
        )

    if not analyze_clicked:
        # Show welcome message
        st.markdown("""
        <div style="text-align: center; padding: 50px 20px;">
            <h2 style="color: #2c3e50;">🚀 Ready to Discover Your Career Path?</h2>
            <p style="color: #34495e; font-size: 18px;">
            Fill in your details on the left and click <strong style="color: #2980b9;">'Analyze Career Options'</strong> to get started!
            </p>
            <div style="margin-top: 30px;">
                <div style="display: inline-block; margin: 10px; padding: 15px; background: rgba(52, 152, 219, 0.1); border-radius: 10px; border: 1px solid #3498db;">
                    <h4 style="color: #2c3e50;">🎯 Smart Matching</h4>
                    <p style="color: #34495e;">AI-powered career recommendations</p>
                </div>
                <div style="display: inline-block; margin: 10px; padding: 15px; background: rgba(39, 174, 96, 0.1); border-radius: 10px; border: 1px solid #27ae60;">
                    <h4 style="color: #2c3e50;">📊 Probability Analysis</h4>
                    <p style="color: #34495e;">Success likelihood for each career</p>
                </div>
                <div style="display: inline-block; margin: 10px; padding: 15px; background: rgba(243, 156, 18, 0.1); border-radius: 10px; border: 1px solid #f39c12;">
                    <h4 style="color: #2c3e50;">🗺️ Learning Paths</h4>
                    <p style="color: #34495e;">Step-by-step career plans</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        display_results(student, advisor)


def display_results(student: Student, advisor: AICareerAdvisor):
    results = advisor.analyze_student(student)

    # Header with student name
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%); 
                padding: 25px; 
                border-radius: 15px; 
                margin-bottom: 30px;
                text-align: center;">
        <h2 style="color: white; margin: 0;">🎯 Career Analysis for {student.name}</h2>
        <p style="color: white; margin: 5px 0 0 0;">AI-Powered Career Recommendations</p>
    </div>
    """, unsafe_allow_html=True)

    # Display top recommendation
    top_rec = results["top_recommendation"]
    if top_rec:
        # Top recommendation cards
        col1, col2, col3 = st.columns(3)

        with col1:
            probability = top_rec["probability"]
            st.metric(
                label="**Success Probability**",
                value=f"{probability:.1%}",
                delta="Confidence Score"
            )

        with col2:
            st.metric(
                label="**Recommended Career**",
                value=top_rec["career"]
            )

        with col3:
            encouragement = advisor.get_encouragement_message(
                probability, top_rec["career"])
            st.info(encouragement)

        # Display probability chart
        display_probability_chart(results["recommendations"])

        # Display fuzzy evaluation
        display_fuzzy_evaluation(top_rec)

        # Display career plan
        display_career_plan(top_rec)

    # Display all recommendations
    st.header("📊 All Career Recommendations")
    display_all_recommendations(results["recommendations"])


def display_probability_chart(recommendations):
    st.subheader("📈 Career Success Probability")

    careers = [rec["career"] for rec in recommendations]
    probabilities = [rec["probability"] for rec in recommendations]

    # Create gradient colors based on probability
    colors = []
    for prob in probabilities:
        if prob >= 0.7:
            colors.append('#27ae60')  # Green
        elif prob >= 0.5:
            colors.append('#f39c12')  # Yellow
        else:
            colors.append('#e74c3c')  # Red

    fig = go.Figure(data=[
        go.Bar(
            x=careers,
            y=probabilities,
            text=[f'{p:.1%}' for p in probabilities],
            textposition='auto',
            marker_color=colors,
            hovertemplate='<b>%{x}</b><br>Probability: %{y:.1%}<extra></extra>'
        )
    ])

    fig.update_layout(
        title="Success Probability for Each Career Path",
        xaxis_title="Career Paths",
        yaxis_title="Success Probability",
        yaxis=dict(tickformat=".0%", range=[0, 1]),
        showlegend=False,
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#2c3e50')
    )

    st.plotly_chart(fig, use_container_width=True)


def display_fuzzy_evaluation(recommendation):
    st.subheader("🎯 Detailed Suitability Analysis")

    fuzzy = recommendation["fuzzy_suitability"]

    # Create columns for metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Suitability Score", f"{fuzzy['fuzzy_score']:.2f}")

    with col2:
        st.metric("Overall Rating", fuzzy["category"])

    with col3:
        st.metric("Academic Evaluation", fuzzy["marks_evaluation"])

    with col4:
        st.metric("Skill Match Level", fuzzy["skill_evaluation"])

    # Progress bars for skill matching
    st.write("**Skill Compatibility:**")
    skill_match = len(set(recommendation['required_skills']) & set(
        st.session_state.get('student_skills', [])))
    total_skills = len(recommendation['required_skills'])
    progress_value = skill_match / total_skills if total_skills > 0 else 0

    st.progress(progress_value)
    st.write(f"**{skill_match} out of {total_skills}** required skills matched")


def display_career_plan(recommendation):
    st.subheader("🗺️ Your Career Achievement Plan")

    plan = recommendation["plan"]

    if "error" not in plan:
        # Plan overview
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Career Path", plan['career'])

        with col2:
            st.metric("Total Steps", plan['total_steps'])

        with col3:
            st.metric("Estimated Duration", plan['estimated_duration'])

        st.write("### 📋 Step-by-Step Action Plan")

        # Display each step with priority indicators
        for step in plan["plan"]:
            priority_color = {
                "High": "#e74c3c",
                "Medium": "#f39c12",
                "Low": "#27ae60"
            }.get(step["priority"], "#95a5a6")

            with st.expander(
                f"Step {step['step']}: {step['action']} • {step['duration']} • "
                f"<span style='color: {priority_color}; font-weight: bold;'>[{step['priority']} Priority]</span>",
                expanded=step["priority"] == "High"
            ):
                st.write(f"**Duration:** {step['duration']}")
                st.write(f"**Priority Level:** {step['priority']}")
                if step["priority"] == "High":
                    st.info("💡 Focus on this step first for maximum impact!")

        # Display missing skills
        if plan["missing_skills"]:
            st.warning("""
            ### ⚠️ Skills to Develop
            Consider focusing on these skills to improve your career prospects:
            """)
            for skill in plan["missing_skills"]:
                st.write(f"- **{skill}**")
    else:
        st.error("Error generating career plan. Please try again.")


def display_all_recommendations(recommendations):
    st.write("### 💼 Complete Career Analysis")

    for i, rec in enumerate(recommendations, 1):
        # Color code based on probability
        prob_color = "#27ae60" if rec["probability"] >= 0.7 else "#f39c12" if rec["probability"] >= 0.5 else "#e74c3c"

        with st.expander(
            f"{i}. **{rec['career']}** - "
            f"<span style='color: {prob_color}; font-weight: bold;'>{rec['probability']:.1%} Success Probability</span> • "
            f"{rec['fuzzy_suitability']['category']}",
            expanded=i <= 2  # Expand first two by default
        ):
            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**Description:** {rec['description']}")
                st.write(f"**Minimum Marks Required:** {rec['min_marks']}%")
                st.write(
                    f"**Suitability Rating:** {rec['fuzzy_suitability']['category']}")

                # Progress for this career
                skill_match = len(set(rec['required_skills']) & set(
                    st.session_state.get('student_skills', [])))
                total_skills = len(rec['required_skills'])
                st.write(f"**Skills Matched:** {skill_match}/{total_skills}")

            with col2:
                st.write("**Required Skills:**")
                for skill in rec["required_skills"]:
                    status = "✅" if skill in st.session_state.get(
                        'student_skills', []) else "❌"
                    color = "#27ae60" if status == "✅" else "#e74c3c"
                    st.write(
                        f"<span style='color: {color}; font-weight: bold;'>{status} {skill}</span>", unsafe_allow_html=True)


# Run the app
if __name__ == "__main__":
    main()
