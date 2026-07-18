from pydantic import BaseModel, Field

class Question(BaseModel):
    question : str =  Field(description="question max_charactes=300")
    options : list[str] = Field(description="brief answer options for this question. default=4, max_character=100 for each")
    explanation : str = Field(description=" Brief Explanation for the correct answer max_characters=200")
    answer_id : int = Field(description="corrent answer it answer starts from index 0")


class QuestionSchema(BaseModel):
    questions : list[Question] = Field(description="List of Questions : default=5")


