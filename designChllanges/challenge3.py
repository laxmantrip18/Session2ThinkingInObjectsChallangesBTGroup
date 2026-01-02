# ---------------------------------------------------------
# 1. The Base and Derived Classes (Polymorphism)
# ---------------------------------------------------------
class Question:
    def __init__(self, text, topic, category):
        self.text = text
        self.topic = topic      # e.g., "Math", "Science"
        self.category = category # e.g., "Easy", "Hard"

    def __repr__(self):
        return f"[{self.topic}-{self.category}] {self.text}"

class MCQ(Question):
    def __init__(self, text, topic, category, options):
        super().__init__(text, topic, category)
        self.options = options

class ParagraphQuestion(Question):
    def __init__(self, text, topic, category):
        super().__init__(text, topic, category)

# ---------------------------------------------------------
# 2. The Manager Class (ExamPortal)
# ---------------------------------------------------------
class ExamPortal:
    def __init__(self):
        self.question_bank = []

    def add_question(self, q):
        self.question_bank.append(q)

    # Requirement 1: Find total number of questions
    def get_total_count(self):
        return len(self.question_bank)

    # Requirement 2: List all questions belonging to a topic
    def get_by_topic(self, topic):
        # List comprehension filtering
        return [q for q in self.question_bank if q.topic == topic]

    # Requirement 3: List all questions belonging to a topic AND category
    def get_by_topic_and_category(self, topic, category):
        return [q for q in self.question_bank if q.topic == topic and q.category == category]

# ---------------------------------------------------------
# 3. Usage
# ---------------------------------------------------------
portal = ExamPortal()

# Adding mixed types of questions
portal.add_question(MCQ("What is 2+2?", "Math", "Easy", ["3", "4", "5"]))
portal.add_question(ParagraphQuestion("Explain Photosynthesis", "Science", "Hard"))
portal.add_question(MCQ("What is the capital of India?", "GK", "Easy", ["Delhi", "Mumbai"]))
portal.add_question(MCQ("Solve for x...", "Math", "Hard", ["1", "2"]))

# Testing Requirement 1
print(f"Total Questions: {portal.get_total_count()}") 
# Output: 4

# Testing Requirement 2 (Topic: Math)
print("\n--- Math Questions ---")
print(portal.get_by_topic("Math")) 
# Output: Returns the 2 Math questions

# Testing Requirement 3 (Topic: Math AND Category: Hard)
print("\n--- Hard Math Questions ---")
print(portal.get_by_topic_and_category("Math", "Hard")) 
# Output: Returns only "Solve for x..."