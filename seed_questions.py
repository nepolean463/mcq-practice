from app import app, db
from models import Question

def seed_data():
    questions = [
        Question(subject="Nursing",
                 question_text="Which of the following is the universal precaution for infection control?",
                 options="Hand washing,Isolation,Use of gloves,Sterilization",
                 answer="Hand washing",
                 q_type="single"),
        Question(subject="Nursing",
                 question_text="Select the signs of hypoglycemia.",
                 options="Sweating,Shivering,Confusion,Polyuria",
                 answer="Sweating,Shivering,Confusion",
                 q_type="multiple"),
        Question(subject="Nursing",
                 question_text="Identify the instrument shown in the image.",
                 options="Scalpel,Forceps,Stethoscope,Thermometer",
                 answer="Stethoscope",
                 q_type="single",
                 image="stethoscope.jpg"),
        Question(subject="General Knowledge",
                 question_text="Who is the current President of India (2025)?",
                 options="Droupadi Murmu,Narendra Modi,Rajnath Singh,Amit Shah",
                 answer="Droupadi Murmu",
                 q_type="single"),
        Question(subject="General Knowledge",
                 question_text="Which of the following are official languages of the UN?",
                 options="English,Hindi,Chinese,French,Russian,Spanish",
                 answer="English,Chinese,French,Russian,Spanish",
                 q_type="multiple"),
    ]

    with app.app_context():
        db.drop_all()
        db.create_all()
        db.session.bulk_save_objects(questions)
        db.session.commit()
        print("✅ Seed data inserted successfully!")

if __name__ == "__main__":
    seed_data()

