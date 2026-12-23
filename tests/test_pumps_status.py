import allure
import pytest

from src.constants import INVALID_PUMP_IDS
from src.models import PumpStateResponse


@allure.feature("Pumps")
@allure.story("Статус помпы")
class TestPumpStatus:

    @allure.title("GET /status возвращает 200 и корректную структуру")
    def test_get_status_ok(self, api_client, valid_pump_id):
        response = api_client.get_status(valid_pump_id)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: {response.text}"
        )

        status = PumpStateResponse.model_validate(response.json())
        assert isinstance(status.is_on, bool), (
            f"Поле is_on должно быть bool, получено {status.is_on}"
        )

    @allure.title("GET /status для невалидного pump_id -> ошибка")
    @pytest.mark.parametrize("invalid_pump_id", INVALID_PUMP_IDS)
    def test_get_status_invalid_pump_id(self, api_client, invalid_pump_id):
        response = api_client.get_status(invalid_pump_id)

        assert response.status_code in (400, 404, 422), (
            f"Ожидался статус 400/404/422 для невалидного pump_id, "
            f"получен {response.status_code}: {response.text}"
        )