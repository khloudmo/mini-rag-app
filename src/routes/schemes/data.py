from pydantic import BaseModel
from typing import Optional

class ProcessRequest(BaseModel):
    file_id: Optional[str] = None
    chunk_size: int = 1000
    overlap_size: int = 20
    do_reset: bool = False