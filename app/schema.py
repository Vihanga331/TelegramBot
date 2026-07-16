from pydantic import BaseModel, Field
from typing import Dict

class Question(BaseModel):
    question : str =  Field(description="question")
    options : list[str] = Field(description="Exactly 4 brief answer options for this question.")
    explanation : str = Field(description=" Brief Explanation for the correct answer")
    answer_id : int = Field(description="corrent answer it answer starts from index 0")


class QuestionSchema(BaseModel):
    questions : list[Question] = Field(description="List of Questions : default = 5")


