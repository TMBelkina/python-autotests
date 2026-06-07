from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.requests.requester import Requester

import requests

class CreditRequester(Requester):
    def post(self, model: CreditRequest) -> CreditResponse:
        url = f"{self.base_url}/credit/request"
        response = requests.post(
            url=url,
            json=model.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)

        if response.status_code in [200, 201]:
            return CreditResponse(**response.json())

        return None