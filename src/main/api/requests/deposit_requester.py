
from src.main.api.requests.requester import Requester
from src.main.api.models.deposit_account_requests_middle import DepositAccountRequest
from src.main.api.models.deposit_account_response_middle import DepositAccount
import requests

class DepositRequester(Requester):
    def post(self, model: DepositAccountRequest) -> DepositAccount | None:
        url = f"{self.base_url}/account/deposit"
        response = requests.post(
            url=url,
            json=model.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        if response.status_code == 200:
            return DepositAccount(**response.json())

        return None
