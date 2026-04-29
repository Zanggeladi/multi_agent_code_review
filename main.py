
        from agents.reviewer import CodeReviewer
        from agents.refactorer import RefactorAgent
        from agents.coordinator import Coordinator

        def main():
            code = '''
def add(a,b):
 return a+b
'''

            coordinator = Coordinator(
                reviewer=CodeReviewer(),
                refactorer=RefactorAgent()
            )

            result = coordinator.process(code)
            print("=== Review ===")
            print(result["review"])
            print("=== Refactored Code ===")
            print(result["refactored_code"])

        if __name__ == "__main__":
            main()
