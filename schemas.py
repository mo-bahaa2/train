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


class ContactMessageCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120, examples=["Ahmed Ali"])
    email: str = Field(..., min_length=3, max_length=200, examples=["ahmed@example.com"])
    service: str = Field(..., min_length=1, max_length=80, examples=["uiux"])
    message: str = Field(..., min_length=1, max_length=4000, examples=["Need a dashboard UI/UX design"])

    @field_validator("name", "service", "message")
    @classmethod
    def strip_non_empty(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Field cannot be empty")
        return cleaned

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        cleaned = v.strip()
        if "@" not in cleaned or "." not in cleaned.split("@")[-1]:
            raise ValueError("Please provide a valid email address")
        return cleaned


class ContactMessageResponse(BaseModel):
    id: int
    name: str
    email: str
    service: str
    message: str
    created_at: datetime


class DeleteContactResponse(BaseModel):
    message: str
    deleted_id: int
