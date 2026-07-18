class QuizBrain:
    def __init__(self,q_list):
        self.question_number = 0
        self.question_list = q_list

    # create a method called still_has_questions()
    # return a boolean depending on the value of question number
    # use the while loop to show the next question until the end
    def still_has_questions(self):
        return self.question_number > len(self.question_list)


    # create a method named next question
    # Retrieve the item at the current question_number from the question_list
    # use the input function to show the user the Question text and ask for user's answer
    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        input(f"Q.{self.question_number}: {current_question.text} (True/False)")









