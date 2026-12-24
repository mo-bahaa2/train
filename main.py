import os
from typing import List, Literal, Optional
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware

from schemas import (
    ContactMessageCreate,
    ContactMessageResponse,
    DeleteContactResponse,
    DeleteSuggestionResponse,
    ToolSuggestionCreate,
    ToolSuggestionResponse,
)
from supabase_client import get_supabase

load_dotenv()

app = FastAPI(
    title="Portfolio Vault API",
    description="FastAPI + Supabase backend for Vault Tool Suggestions with Swagger UI.",
    version="1.0.0",
)

raw_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000")
allowed_origins = [origin.strip() for origin in raw_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TABLE_NAME = "tool_suggestions"
CONTACT_TABLE_NAME = "contact_messages"


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "docs": "/docs"}


@app.post(
    "/api/suggestions",
    response_model=ToolSuggestionResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tool Suggestions"],
    summary="Submit a new tool suggestion",
)
def create_suggestion(payload: ToolSuggestionCreate):
    supabase = get_supabase()
    data = {
        "contributor_name": payload.contributor_name,
        "tool_url": payload.tool_url,
        "tool_category": payload.tool_category,
        "tool_note": payload.tool_note,
    }
    response = supabase.table(TABLE_NAME).insert(data).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to save suggestion")
    return response.data[0]


@app.get(
    "/api/suggestions",
    response_model=List[ToolSuggestionResponse],
    tags=["Tool Suggestions"],
    summary="List all tool suggestions ordered by id",
)
def list_suggestions(
    order: Literal["asc", "desc"] = Query(
        default="asc", description="Sort suggestions by id (asc or desc)"
    ),
    category: Optional[str] = Query(
        default=None, description="Optional filter by tool_category"
    ),
):
    supabase = get_supabase()
    query = supabase.table(TABLE_NAME).select("*")
    if category:
        query = query.eq("tool_category", category)
    query = query.order("id", desc=(order == "desc"))
    response = query.execute()
    return response.data or []


@app.delete(
    "/api/suggestions/{suggestion_id}",
    response_model=DeleteSuggestionResponse,
    tags=["Tool Suggestions"],
    summary="Delete a tool suggestion by id",
)
def delete_suggestion(suggestion_id: int):
    supabase = get_supabase()
    existing = (
        supabase.table(TABLE_NAME)
        .select("id")
        .eq("id", suggestion_id)
        .execute()
    )
    if not existing.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Suggestion with id={suggestion_id} not found",
        )

    supabase.table(TABLE_NAME).delete().eq("id", suggestion_id).execute()
    return DeleteSuggestionResponse(
        message="Suggestion deleted successfully",
        deleted_id=suggestion_id,
    )


# ==========================================
# CONTACT MESSAGES (/contact)
# ==========================================


@app.post(
    "/api/contact",
    response_model=ContactMessageResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Contact Messages (/contact)"],
    summary="Submit a new Contact Me message",
)
def create_contact_message(payload: ContactMessageCreate):
    supabase = get_supabase()
    data = {
        "name": payload.name,
        "email": payload.email,
        "service": payload.service,
        "message": payload.message,
    }
    response = supabase.table(CONTACT_TABLE_NAME).insert(data).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to save contact message")
    return response.data[0]


@app.get(
    "/api/contact",
    response_model=List[ContactMessageResponse],
    tags=["Contact Messages (/contact)"],
    summary="List all Contact Me messages ordered by id",
)
def list_contact_messages(
    order: Literal["asc", "desc"] = Query(
        default="asc", description="Sort contact messages by id (asc or desc)"
    ),
    service: Optional[str] = Query(
        default=None, description="Optional filter by requested service"
    ),
):
    supabase = get_supabase()
    query = supabase.table(CONTACT_TABLE_NAME).select("*")
    if service:
        query = query.eq("service", service)
    query = query.order("id", desc=(order == "desc"))
    response = query.execute()
    return response.data or []


@app.delete(
    "/api/contact/{message_id}",
    response_model=DeleteContactResponse,
    tags=["Contact Messages (/contact)"],
    summary="Delete a Contact Me message by id",
)
def delete_contact_message(message_id: int):
    supabase = get_supabase()
    existing = (
        supabase.table(CONTACT_TABLE_NAME)
        .select("id")
        .eq("id", message_id)
        .execute()
    )
    if not existing.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Contact message with id={message_id} not found",
        )

    supabase.table(CONTACT_TABLE_NAME).delete().eq("id", message_id).execute()
    return DeleteContactResponse(
        message="Contact message deleted successfully",
        deleted_id=message_id,
    )
