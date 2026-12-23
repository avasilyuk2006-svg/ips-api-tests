from pydantic import BaseModel
from typing import List, Optional


class PumpStateResponse(BaseModel):
    is_on: bool
    current_glucose_value: float
    glucose_level: str
    alert_level: str
    bolus_status: str
    basal_speed_pct: float
    manual_action_required: bool
    message: str
    action_message: str
    alerts_count: int


class Alert(BaseModel):
    level: str
    level_str: str
    message: str
    action_message: str
    timestamp: str


class AlertRequest(BaseModel):
    level: str
    level_str: str
    message: str
    action_message: str
    timestamp: str


class ResetBlockResponse(BaseModel):
    status: str
    message: str


class ValidationErrorDetail(BaseModel):
    loc: List[str | int]
    msg: str
    type: str
    input: Optional[str] = None
    ctx: Optional[dict] = None


class ValidationErrorResponse(BaseModel):
    detail: List[ValidationErrorDetail]