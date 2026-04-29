
import ast
import astor

class RefactorAgent:
    def refactor(self, code: str) -> str:
        try:
            tree = ast.parse(code)
            return astor.to_source(tree)
        except Exception:
            return code  # fallback
