# AI Project Idea Validator
# Objective: To analyze project ideas and provide feedback on usefulness, difficulty, freelancing potential, and improvement suggestions using AI-style rule-based logic.

print("=====AI Project Idea Validator=====")

idea = input("\nEnter Your Project Idea:\n").lower()

print("\n=====Project Analysis=====\n")


if "resume" in idea:
    print("Usefulness: High")
    print("Difficulty: Intermediate")
    print("Freelancing Potential: High")
    print("Suggestion: Add PDF export feature.")

elif "chatbot" in idea:
    print("Usefulness: High")
    print("Difficulty: Intermediate")
    print("Freelancing Potential: High")
    print("Suggestion: Add custom training data.")

elif "invoice" in idea:
    print("Usefulness: High")
    print("Difficulty: Easy")
    print("Freelancing Potential: Medium")
    print("Suggestion: Add PDF invoice generation.")

elif "portfolio" in idea:
    print("Usefulness: Medium")
    print("Difficulty: Easy")
    print("Freelancing Potential: Medium")
    print("Suggestion: Add portfolio scoring.")

elif "ai" in idea:
    print("Usefulness: High")
    print("Difficulty: Intermediate")
    print("Freelancing Potential: High")
    print("Suggestion: Add customization options.")

else:
    print("Usefulness: Medium")
    print("Difficulty: Intermediate")
    print("Freelancing Potential: Medium")
    print("Suggestion: Research similar projects and add unique features.")
