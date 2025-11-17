from pydantic import BaseModel, Field
from typing import Optional, Literal


class UserInputSchema(BaseModel):
    name: Optional[str] = Field(None, description="User's name")
    age: Optional[int] = Field(None, description="User's age")
    
    # Highest qualification
    education_level: Literal[
        "10th",
        "12th",
        "Diploma",
        "Graduate",
        "Postgraduate",
        "Other"
    ] = Field(..., description="User's current education level")
    
    # Stream after 12th (optional when education is below 12th)
    stream: Optional[Literal["Science", "Commerce", "Arts", "None"]] = Field(
        None, description="Stream chosen by the user"
    )
    
    # Career intent for guidance
    career_goal: Optional[str] = Field(
        None, example="I want to become a Bank Manager",
        description="User's banking career goal"
    )
    
    # User’s query (main chatbot message)
    query: str = Field(
        ..., 
        example="What stream should I choose to get into banking?",
        description="User's question for the chatbot"
    )
    
    # Banking knowledge level
    knowledge_level: Optional[Literal["beginner", "intermediate", "advanced"]] = Field(
        None, description="User's knowledge level about banking exams"
    )
