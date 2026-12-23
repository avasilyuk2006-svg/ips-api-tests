import allure
import pytest

from src.constants import INVALID_PUMP_IDS, GLUCOSE_NORMAL
from src.models import ResetBlockResponse


@allure.feature("Pumps")
@allure.story("Сброс блокировки")
class TestPumpBlockReset:

    @allure.title("POST /block/reset возвращает 200 и корректную структуру")
    def test_reset_block_ok(self, api_client, valid_pump_id, send_glucose):
        send_glucose(valid_pump_id, GLUCOSE_NORMAL)

        response = api_client.reset_block(valid_pump_id)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: {response.text}"
        )

        result = ResetBlockResponse.model_validate(response.json())
        assert result.status == "OK", (
            f"Ожидался status='OK', получен {result.status}"
        )

    @allure.title("POST /block/reset для невалидного pump_id -> ошибка")
    @pytest.mark.parametrize("invalid_pump_id", INVALID_PUMP_IDS)
    def test_reset_block_invalid_pump_id(self, api_client, invalid_pump_id):
        response = api_client.reset_block(invalid_pump_id)

        assert response.status_code in (400, 403, 404, 422), (
            f"Ожидался статус 400/403/404/422, получен {response.status_code}: {response.text}"
        )