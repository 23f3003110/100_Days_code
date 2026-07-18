from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = [] # a list of questions named question bank
for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    # create a new object from Question class \
    new_question = Question(question_text,question_answer) # you can also set them as positional parameters
    question_bank.append(new_question)


quiz = QuizBrain(question_bank)
while quiz.still_has_questions():
    quiz.next_quest



