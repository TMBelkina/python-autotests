import pytest

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_requests_middle import DepositAccountRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.requests.transfer_requester import TransferRequester
from src.main.api.specs.requests_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.deposit_requester import DepositRequester




@pytest.mark.api
class TestCreateAccount:
    def test_create_account(self):
        create_user_request = CreateUserRequest(username="Mtanya2019", password="Pas!sw0rd", role="ROLE_USER")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        response_first = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Mtanya2019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        response_second = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Mtanya2019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        deposit_request = DepositAccountRequest(accountId=response_first.id, amount=1000.5)

        deposit_response = DepositRequester(
            request_spec=RequestSpecs.auth_headers(username="Mtanya2019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok()
        ).post(deposit_request)

        transfer_request = TransferRequest(fromAccountId=response_first.id, toAccountId=response_second.id, amount=550)

        transfer_response = TransferRequester(
            request_spec=RequestSpecs.auth_headers(username="Mtanya2019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok()
        ).post(transfer_request)

    def test_transfer_zero_amount(self):
        create_user_request = CreateUserRequest(username="MtanyZero2024", password="Pas!sw0rd", role="ROLE_USER")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        response_first = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="MtanyZero2024", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        response_second = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="MtanyZero2024", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        deposit_request = DepositAccountRequest(accountId=response_first.id, amount=1000.5)

        deposit_response = DepositRequester(
            request_spec=RequestSpecs.auth_headers(username="MtanyZero2024", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok()
        ).post(deposit_request)

        transfer_request = TransferRequest(
            fromAccountId=response_first.id,
            toAccountId=response_second.id,
            amount=0
        )

        transfer_response = TransferRequester(
            request_spec=RequestSpecs.auth_headers(username="MtanyZero2024", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_bad()
        ).post(transfer_request)
