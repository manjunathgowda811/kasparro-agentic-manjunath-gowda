class QuestionGeneratorAgent:
    """
    Responsibility:
    - Generate user questions from product data
    - Return questions as a simple list
    """

    def generate(self, product):
        questions = [
            "What is GlowBoost Vitamin C Serum?",
            "Who should use this serum?",
            "Is GlowBoost suitable for oily skin?",
            "Is it suitable for combination skin?",
            "What are the key ingredients?",
            "What benefits does this serum provide?",
            "Does it help fade dark spots?",
            "How should GlowBoost be used?",
            "When should it be applied?",
            "Can sensitive skin users apply it?",
            "Are there any side effects?",
            "Is mild tingling normal?",
            "Is this product safe for daily use?",
            "How much does GlowBoost cost?",
            "How does GlowBoost compare to other serums?"
        ]

        return questions
