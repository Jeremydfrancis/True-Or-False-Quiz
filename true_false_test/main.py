from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
from rich.console import Console
console = Console()
question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["answer"]
    new_question = Question(question_text,question_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)
while quiz.still_has_question():
    quiz.next_question()

console.print("\n\n[cyan]---QUIZ COMPLETE---[/cyan]\n\n", justify="center")
console.print(f"Score: [bright_green]{(quiz.score/quiz.question_number):.2%}[/bright_green]", justify="center")



