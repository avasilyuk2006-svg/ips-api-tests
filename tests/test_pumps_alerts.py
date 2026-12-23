import allure
import pytest
from pydantic import TypeAdapter

from src.constants import GLUCOSE_LOW, INVALID_PUMP_IDS
from src.models import Alert


@allure.feature("Pumps")
@allure.story("Оповещения")
class TestPumpAlerts:

    @allure.title("GET /alerts возвращает 200 и список алертов")
    def test_get_alerts_ok(self, api_client, valid_pump_id):
        response = api_client.get_alerts(valid_pump_id)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: {response.text}"
        )

        alerts = TypeAdapter(list[Alert]).validate_python(response.json())
        assert isinstance(alerts, list), (
            f"Ожидался список алертов, получен {type(alerts)}"
        )

    @allure.title("GET /alerts для невалидного pump_id -> ошибка")
    @pytest.mark.parametrize("invalid_pump_id", INVALID_PUMP_IDS)
    def test_get_alerts_invalid_pump_id(self, api_client, invalid_pump_id):
        response = api_client.get_alerts(invalid_pump_id)

        assert response.status_code in (400, 404, 422), (
            f"Ожидался статус 400/404/422, получен {response.status_code}: {response.text}"
        )

    @allure.title("DELETE /alerts удаляет алерт по телу запроса")
    def test_delete_alert_ok(self, api_client, valid_pump_id, send_glucose):
        send_glucose(valid_pump_id, GLUCOSE_LOW)

        alerts_response = api_client.get_alerts(valid_pump_id)
        alerts = TypeAdapter(list[Alert]).validate_python(alerts_response.json())

        assert alerts, "Для удаления нужен хотя бы один алерт"

        payload = alerts[0].model_dump()
        response = api_client.delete_alert(valid_pump_id, payload)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: {response.text}"
        )

    @allure.title("DELETE /alerts/all удаляет все алерты")
    def test_delete_all_alerts_ok(self, api_client, valid_pump_id, send_glucose):
        send_glucose(valid_pump_id, GLUCOSE_LOW)

        response = api_client.delete_all_alerts(valid_pump_id)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: {response.text}"
        )