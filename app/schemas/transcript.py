from pydantic import BaseModel
from typing import List, Optional

class ActionItem(BaseModel):
    task: str
    owner: Optional[str] = "Unassigned"
    deadline: Optional[str] = "TBD"

class RefineResponse(BaseModel):
    intent_summary: str
    refined_text: str
    key_entities: List[str]
    action_items: List[ActionItem]
    decisions_made: List[str]