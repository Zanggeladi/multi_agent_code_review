
class CodeReviewer:
    def review(self, code: str) -> str:
        issues = []
        if "  " in code:
            issues.append("Code contains inconsistent indentation.")
        if "def " in code and "(" in code and ")" in code:
            if ":" not in code:
                issues.append("Function definition missing colon.")
        if not issues:
            return "No major issues found."
        return "\n".join(issues)
