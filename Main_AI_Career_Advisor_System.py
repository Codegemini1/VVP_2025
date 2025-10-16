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
            return f"तुम्ही उत्तम {career_name} बनू शकता! 🚀"
        elif probability >= 0.6:
            return f"तुमच्यात {career_name} ची खूप चांगली क्षमता आहे! 💪"
        elif probability >= 0.4:
            return f"थोडा अधिक प्रयत्न करा, तुम्ही {career_name} बनू शकता! 📚"
        else:
            return f"पाया मजबूत करा, {career_name} ची दिशा घेऊ शकता! 🌟"
