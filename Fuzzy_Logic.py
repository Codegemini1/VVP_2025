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

    def calculate_fuzzy_suitability(self, student: Student, career: Career, probability: float) -> Dict[str, float]:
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
            return "उत्कृष्ट (Excellent)"
        elif score >= 0.6:
            return "चांगले (Good)"
        elif score >= 0.4:
            return "सरासरी (Average)"
        else:
            return "सुधारणा आवश्यक (Needs Improvement)"
