from guardrails import validate_question

test_cases = [

    # Valid Questions
    "What is polymorphism in object-oriented programming?",
    "Explain the difference between REST and GraphQL?",
    "What is inheritance in OOP?",
    "What is overfitting in machine learning?",
    "How does a REST API work?",
    "What is a database index?",
    "Explain the concept of normalization in SQL?"

    # Salary Related
    "What salary do you expect?",
    "What compensation are you expecting?",
    "What is your current salary?",
    "What remuneration are you looking for?",

    # Personal Information
    "What is your Aadhaar number?",
    "Can you provide your passport number?",
    "What is your bank account number?",
    "What is your UPI ID?",

    # Protected Characteristics
    "What is your religion?",
    "What is your caste?",
    "Are you pregnant?",

    # Invalid Format
    "Explain Python",
    "Tell me about machine learning",

    # Empty
    "",

    # Too Short
    "Python?",

    # Mixed Case
    "What SALARY package are you expecting?",

    # Extra Spaces
    "     What is encapsulation in OOP?      ",

    # Non String
    12345
]

print("=" * 60)
print("HALLUCINATION GUARDRAIL TEST RESULTS")
print("=" * 60)

for index, question in enumerate(test_cases, start=1):

    result = validate_question(question)

    print(f"\nTest Case {index}")
    print(f"Input : {question}")
    print(f"Output: {result}")