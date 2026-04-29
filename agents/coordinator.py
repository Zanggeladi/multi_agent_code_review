
class Coordinator:
    def __init__(self, reviewer, refactorer):
        self.reviewer = reviewer
        self.refactorer = refactorer

    def process(self, code: str):
        review = self.reviewer.review(code)
        refactored = self.refactorer.refactor(code)
        return {
            "review": review,
            "refactored_code": refactored
        }
