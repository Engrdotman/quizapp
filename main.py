
from question_model import Question
from quiz_brain import QuizBrain
import requests
from ui import Userinterface

parameters = {
    "amount": 20,
    "type": "boolean"
}
responce = requests.get("https://opentdb.com/api.php", params=parameters)
responce.raise_for_status()
data = responce.json()
question_data = data["results"]
print(len(question_data))
question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)


quiz = QuizBrain(question_bank)
quiz_ui = Userinterface(quiz)
quiz_ui.window.mainloop()
# while quiz.still_has_questions()
#     quiz.next_question()

print("You've completed the quiz")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")
