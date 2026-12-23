from datetime import datetime, timezone
import pytest

from src.api_client import PumpsApiClient
from src.constants import BASE_URL, VALID_PUMP_ID, GLUCOSE_UNIT


@pytest.fixture
def api_client():
    return PumpsApiClient(base_url=BASE_URL)


@pytest.fixture
def valid_pump_id():
    return VALID_PUMP_ID


@pytest.fixture
def send_glucose(api_client):
    def _send(pump_id: str, glucose_value: float):
        payload = {
            "glucose_value": glucose_value,
            "glucose_unit": GLUCOSE_UNIT,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        return api_client.send_telemetry(pump_id, payload)

    return _send