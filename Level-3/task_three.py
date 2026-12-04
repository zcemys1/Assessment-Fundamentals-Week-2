
class Assessment:

    """A single assessment"""
    def __init__(self, name: str, type: str, score: float):

        valid_type= ["multiple-choice","technical", "presentation" ]

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string")
        if not isinstance(type, str) or not type.strip():
            raise ValueError("Type must be a non-empty string")  
        if type not in valid_type:
            raise ValueError
        if not isinstance(score, (int,float)):
            raise TypeError("Score must be a float")
        if score < 0 or score > 100:
            raise ValueError("Score must be within 0-100")
        self.name = name
        self.type = type
        self.score = score
        self.weighting = None

    def calculate_score(self):
        if self.weighting == None:
            return None
        return self.weighting * self.score

class Trainee:
    """A single trainee"""
    def __init__(self, name: str, email: str, date_of_birth: date, assessments: list[Assessment]=None):
        """runs when a trainee is registered"""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string")
        if not isinstance(email, str) or not email.strip():
            raise ValueError("Email must be a non empty string")
        if assessments is None:
            assessments = []
        if not isinstance(assessments,list):
            raise TypeError("Assessments must be a list")
        for a in assessments:
            if not isinstance(a, Assessment):
                raise TypeError
        if not isinstance(date_of_birth, date):
            raise TypeError("Date of birth must be a date")

        
        self.name = name
        self.email = email
        self.assessments = assessments
        self.date_of_birth = date_of_birth

    def get_age(self) -> int:
        """Returns age of trainee"""
        today = date.today()
        age = today.year - self.date_of_birth.year

        if (today.month,today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1
        return age

    def add_assessment(self, assessment: Assessment) -> None:
        """Adds assessment to trainees list of assessment"""        
        if not isinstance(assessment,Assessment):
            raise TypeError
        return self.assessments.append(assessment)

    def get_assessment(self,name: str) -> Assessment | None:
        for a in self.assessments:
            if name == a.name:
                return a
        return None

    def get_assessment_of_type(self, type:str) -> list[Assessment]:
        if type not in ["multiple-choice","technical", "presentation" ]:
            raise ValueError("This type of assessment doesn't exist")
        assessment_list = []
        for a in self.assessments:
            if type == a.type:
                assessment_list.append(a)
        return assessment_list
    
class MultipleChoiceAssessment(Assessment):
    def __init__(self,name:str,score:float):
        super().__init__(name, "multiple-choice", score)
        self.weighting = 0.7

class TechnicalAssessment(Assessment):
    def __init__(self,name:str,score:float):
        super().__init__(name, "technical", score)
        self.weighting = 1


class PresentationAssessment(Assessment):
    def __init__(self,name:str,score:float):
        super().__init__(name, 'presentation', score)
        self.weighting = 0.6


class Question:

    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        self.question = question
        self.chosen_answer = chosen_answer
        self.correct_answer = correct_answer


class Quiz:

    def __init__(self, questions: list, name: str, type: str):
        self.questions = questions
        self.name = name
        self.type = type


class Marking:

    def __init__(self, quiz: Quiz) -> None:
        if not isinstance(quiz,Quiz):
            raise TypeError
        self._quiz = quiz

    def mark(self) -> int:
        counter = 0
        question_amount = 0
        for q in self._quiz.questions:
            question_amount += 1
            if q.chosen_answer == q.correct_answer:
                counter +=1
        if question_amount == 0:
            return 0
        score_percent = (counter/question_amount) *100
        return round(score_percent)

    def generate_assessment(self) -> Assessment:
        if self._quiz.type == "multiple-choice":
            return MultipleChoiceAssessment(self._quiz.name,self.mark())
        if self._quiz.type == "technical":
            return TechnicalAssessment(self._quiz.name,self.mark())
        if self._quiz.type == "presentation":
            return PresentationAssessment(self._quiz.name,self.mark())
        


if __name__ == "__main__":
    # Example questions and quiz
    questions = [
        Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
        Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
        Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
        Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
        Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
    ]
    quiz = Quiz(questions, "Maths Quiz", "multiple-choice")

    # Add an implementation for the Marking class below to test your code
