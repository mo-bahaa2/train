from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class ToolSuggestionCreate(BaseModel):
    contributor_name: str = Field(..., min_length=1, max_length=120, examples=["Mohamed Bahaa"])
    tool_url: str = Field(..., min_length=4, max_length=500, examples=["https://21st.dev"])
    tool_category: str = Field(..., min_length=1, max_length=80, examples=["UI Components"])
    tool_note: Optional[str] = Field(default=None, max_length=1000, examples=["Great React & Tailwind components"])

    @field_validator("contributor_name", "tool_category")
    @classmethod
    def strip_required(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Field cannot be empty")
        return cleaned

    @field_validator("tool_url")
    @classmethod
    def validate_url(cls, v: str) -> str:
        cleaned = v.strip()
        if not (cleaned.startswith("http://") or cleaned.startswith("https://")):
            raise ValueError("tool_url must start with http:// or https://")
        return cleaned

    @field_validator("tool_note")
    @classmethod
    def clean_note(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        cleaned = v.strip()
        return cleaned if cleaned else None


class ToolSuggestionResponse(BaseModel):
    id: int
    contributor_name: str
    tool_url: str
    tool_category: str
    tool_note: Optional[str] = None
    created_at: datetime


class DeleteSuggestionResponse(BaseModel):
    message: str
    deleted_id: int
