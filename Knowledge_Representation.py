import json
import random
from typing import Dict, List, Any
from dataclasses import dataclass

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
                required_skills=["Python", "Machine Learning", "Deep Learning", "Mathematics"],
                required_interests=["AI", "Programming", "Research"],
                min_marks=75.0,
                description="Build and deploy AI models and systems"
            ),
            "Data Scientist": Career(
                name="Data Scientist",
                required_skills=["Python", "Statistics", "Data Analysis", "Machine Learning"],
                required_interests=["Data", "Analysis", "Programming"],
                min_marks=70.0,
                description="Extract insights from data and build predictive models"
            ),
            "Web Developer": Career(
                name="Web Developer",
                required_skills=["JavaScript", "HTML/CSS", "React", "Node.js"],
                required_interests=["Web Development", "Design", "Programming"],
                min_marks=60.0,
                description="Build and maintain websites and web applications"
            ),
            "Research Scientist": Career(
                name="Research Scientist",
                required_skills=["Research Methodology", "Mathematics", "Publications"],
                required_interests=["Research", "Academia", "Innovation"],
                min_marks=85.0,
                description="Conduct research and publish papers in academic journals"
            )
        }
    
    def _initialize_skills_hierarchy(self) -> Dict[str, List[str]]:
        return {
            "Programming": ["Python", "JavaScript", "Java", "C++"],
            "Data Science": ["Statistics", "Data Analysis", "Machine Learning", "Data Visualization"],
            "AI/ML": ["Machine Learning", "Deep Learning", "Natural Language Processing", "Computer Vision"],
            "Web Development": ["HTML/CSS", "JavaScript", "React", "Node.js", "Database"]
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