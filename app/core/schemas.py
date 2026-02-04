from pydantic import BaseModel
from typing import Optional, List, Dict

class AnalyzeRequest(BaseModel):
    user_query: Optional[str] = None
    document_text: Optional[str] = None
    user_location: Optional[str] = None


