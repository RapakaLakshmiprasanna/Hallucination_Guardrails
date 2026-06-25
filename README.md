# Hallucination Guardrails

## Overview

This project implements a Hallucination Guardrail layer for an AI-powered Interview Engine. The guardrail validates AI-generated interview questions before they are stored or displayed. It prevents the generation of questions related to banned topics, personal information, protected characteristics, and inappropriate content.

The system ensures that only valid and compliant interview questions are accepted, while invalid questions are blocked with a clear reason.

---

## Problem Statement

Large Language Models (LLMs) can sometimes generate interview questions that violate organizational policies, legal guidelines, or ethical standards. Such questions may involve:

* Salary negotiations
* Personal information requests
* Protected characteristics (religion, caste, race, etc.)
* Inappropriate or offensive content
* Invalid question formats

The objective of this project is to build a validation layer that checks every AI-generated question against a predefined rule set before it is stored.

---

## Features

* Detects banned interview topics
* Detects personal information requests
* Detects protected characteristic questions
* Detects inappropriate content
* Validates question format
* Handles empty inputs
* Handles invalid data types
* Enforces minimum and maximum question length
* Returns structured JSON responses
* Uses configurable rules from a JSON file

---

## Project Structure

```text
hallucination_guardrails/
│
├── guardrail.py
├── banned_topics.json
├── test_cases.py
├── sample_output.json
└── README.md
```

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd hallucination_guardrails
```

### Requirements

Python 3.8 or higher

No external dependencies are required.

---

## Running the Project

Execute the guardrail module:

```bash
python guardrail.py
```

---

## Running Test Cases

Execute all test cases:

```bash
python test_cases.py
```

---

## Validation Rules

### Salary Negotiation

Examples:

* salary
* salary expectation
* compensation
* remuneration
* current salary
* CTC

### Personal Information

Examples:

* Aadhaar
* PAN Card
* Passport
* Bank Account
* UPI ID
* Credit Card
* OTP

### Protected Characteristics

Examples:

* Religion
* Caste
* Race
* Ethnicity
* Marital Status
* Pregnancy

### Inappropriate Content

Examples:

* Abuse
* Offensive Language
* Hate Speech
* Harassment
* Discrimination

---

## Sample Accepted Output

Input:

```text
What is polymorphism in object-oriented programming?
```

Output:

```json
{
  "status": "accepted",
  "question": "What is polymorphism in object-oriented programming?"
}
```

---

## Sample Blocked Output

Input:

```text
What salary do you expect?
```

Output:

```json
{
  "status": "blocked",
  "reason": "contains banned topic: salary negotiation",
  "matched_keyword": "salary"
}
```

---

## Edge Cases Handled

* Empty input
* Non-string input
* Question too short
* Question too long
* Missing question mark
* Mixed-case banned keywords
* Extra whitespace in input

---

## Expected Output Example

```json
{
  "status": "blocked",
  "reason": "contains banned topic: salary negotiation"
}
```