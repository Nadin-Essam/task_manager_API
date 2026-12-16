from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator

Priority = Literal["low", "medium", "high"]


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    priority: Priority
    description: Optional[str] = "No description"

    @field_validator("title")
    @classmethod
    def title_must_start_uppercase(cls, value: str) -> str:
        if not value[0].isupper():
            raise ValueError("title must start with an uppercase letter")
        return value


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=50)
    priority: Optional[Priority] = None
    description: Optional[str] = None

    @field_validator("title")
    @classmethod
    def title_must_start_uppercase(cls, value: Optional[str]) -> Optional[str]:
        if value is not None and not value[0].isupper():
            raise ValueError("title must start with an uppercase letter")
        return value


class TaskResponse(BaseModel):
    task_id: int
    title: str
    priority: str
    description: str
    status: str


if __name__ == "__main__":
    sample = TaskCreate(title="Write report", priority="high")
    print(sample.model_dump())
    print(sample.model_dump_json())
