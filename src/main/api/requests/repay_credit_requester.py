from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.repay_credit_response import RepayCreditResponse
from src.main.api.models.transfer_response import TransferResponse
from src.main.api.requests.requester import Requester
from src.main.api.models.transfer_request import TransferRequest
import requests

class RepayCreditRequester(Requester):
    def post(self, model: RepayCreditRequest) -> RepayCreditResponse:
        url=f"{self.base_url}/credit/repay"
        response=requests.post(
            url=url,
            json=model.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        if response.status_code == 200:
            return RepayCreditResponse(**response.json())
        else:
            return response.json().get('error', 'Unknown error')