from pydantic import BaseModel
from typing import Dict

class Question(BaseModel):
    question : str
    options : list[str]
    explanation : str
    answer_id : int 


class QuestionSchema(BaseModel):
    question_id : list[Question]




