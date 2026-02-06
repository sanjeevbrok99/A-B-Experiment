from pydantic import BaseModel
from typing import Dict


class Experiment(BaseModel):
    name: str
    variants: Dict[str, int]  
