from flask import Flask, render_template, request
from models import db, Question
import random

app = Flask(__name__)
app.config.from_object("config")
db.init_app(app)

@app.route("/")
def index():
    subjects = db.session.query(Question.subject).distinct().all()
    subjects = [s[0] for s in subjects]
    return render_template("index.html", subjects=subjects)

@app.route("/quiz/<subject>", methods=["GET", "POST"])
def quiz(subject):
    questions = Question.query.filter_by(subject=subject).all()
    random.shuffle(questions)
    if request.method == "POST":
        score = 0
        total = len(questions)
        answers = {}
        for q in questions:
            user_answer = request.form.getlist(str(q.id))
            if sorted(user_answer) == sorted(q.answer.split(",")):
                score += 1
            answers[q.id] = user_answer
        return render_template("result.html", score=score, total=total, questions=questions, answers=answers)
    return render_template("quiz.html", questions=questions, subject=subject)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)

