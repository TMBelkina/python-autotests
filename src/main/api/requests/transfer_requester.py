from src.main.api.models.transfer_response import TransferResponse
from src.main.api.requests.requester import Requester
from src.main.api.models.transfer_request import TransferRequest
import requests

class TransferRequester(Requester):
    def post(self, model: TransferRequest) -> TransferResponse | None:
        url=f"{self.base_url}/account/transfer"
        response=requests.post(
            url=url,
            json=model.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)

        if response.status_code == 200:
            return TransferResponse(**response.json())

        return None
