from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.requests.credit_requester import CreditRequester
from src.main.api.specs.requests_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
import pytest


@pytest.mark.api
class TestCreditMiddle:
    def test_credit(self):
        create_user_request = CreateUserRequest(username="M1ax1019", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="M1ax1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()
        credit_request = CreditRequest(accountId=account_response.id, amount=5000, termMonths=12)
        credit_response = CreditRequester(
            request_spec=RequestSpecs.auth_headers(username="M1ax1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post(credit_request)

    def test_credit_invalid_already_has_credit(self):
        create_user_request = CreateUserRequest(username="Maxi101", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Maxi101", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()


        credit_request1 = CreditRequest(accountId=account_response.id, amount=10000, termMonths=12)
        CreditRequester(
            request_spec=RequestSpecs.auth_headers(username="Maxi101", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post(credit_request1)


        credit_request2 = CreditRequest(accountId=account_response.id, amount=5000, termMonths=6)
        CreditRequester(
            request_spec=RequestSpecs.auth_headers(username="Maxi101", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_not_found()
        ).post(credit_request2)