import pytest
import requests

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_requests_middle import DepositAccountRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.specs.requests_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.deposit_requester import DepositRequester



@pytest.mark.api
class TestCreateAccount:
    def test_deposit_account(self):
        create_user_request = CreateUserRequest(username="Tmanya2019", password="Pas!sw0rd", role="ROLE_USER")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Tmanya2019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        assert response.balance == 0

        deposit_request = DepositAccountRequest(accountId=response.id, amount=1000.5)

        deposit_response = DepositRequester(
            request_spec=RequestSpecs.auth_headers(username="Tmanya2019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok()
        ).post(deposit_request)

        assert deposit_response.id == response.id
        assert deposit_response.balance == 1000.5

    def test_deposit_excessive_amount(self):
        create_user_request = CreateUserRequest(username="Excess204", password="Pas!sw0rd", role="ROLE_USER")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Excess204", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        assert response.balance == 0

        deposit_request = DepositAccountRequest(accountId=response.id, amount=999999999.99)

        deposit_response = DepositRequester(
            request_spec=RequestSpecs.auth_headers(username="Excess204", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_bad()
        ).post(deposit_request)