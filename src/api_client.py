import allure
import requests

from src.constants import BASE_URL, DEFAULT_TIMEOUT


class PumpsApiClient:
    def __init__(self, base_url: str = BASE_URL, timeout: int = DEFAULT_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    @allure.step("GET /api/v1/pumps/{pump_id}/status")
    def get_status(self, pump_id: str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/api/v1/pumps/{pump_id}/status",
            timeout=self.timeout,
        )

    @allure.step("GET /api/v1/pumps/{pump_id}/alerts")
    def get_alerts(self, pump_id: str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/api/v1/pumps/{pump_id}/alerts",
            timeout=self.timeout,
        )

    @allure.step("DELETE /api/v1/pumps/{pump_id}/alerts")
    def delete_alert(self, pump_id: str, payload: dict) -> requests.Response:
        return self.session.delete(
            f"{self.base_url}/api/v1/pumps/{pump_id}/alerts",
            json=payload,
            timeout=self.timeout,
        )

    @allure.step("DELETE /api/v1/pumps/{pump_id}/alerts/all")
    def delete_all_alerts(self, pump_id: str) -> requests.Response:
        return self.session.delete(
            f"{self.base_url}/api/v1/pumps/{pump_id}/alerts/all",
            timeout=self.timeout,
        )

    @allure.step("POST /api/v1/pumps/{pump_id}/block/reset")
    def reset_block(self, pump_id: str) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/api/v1/pumps/{pump_id}/block/reset",
            timeout=self.timeout,
        )

    @allure.step("POST /api/v1/pumps/{pump_id}/bolus/deliver")
    def deliver_bolus(self, pump_id: str) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/api/v1/pumps/{pump_id}/bolus/deliver",
            timeout=self.timeout,
        )

    @allure.step("POST /api/v1/pumps/{pump_id}/telemetry")
    def send_telemetry(self, pump_id: str, payload: dict) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/api/v1/pumps/{pump_id}/telemetry",
            json=payload,
            timeout=self.timeout,
        )