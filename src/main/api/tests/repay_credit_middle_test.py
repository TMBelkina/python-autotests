import pytest

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.requests.credit_requester import CreditRequester
from src.main.api.requests.repay_credit_requester import RepayCreditRequester
from src.main.api.specs.requests_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs


@pytest.mark.api

class TestRepayCredit:
    def test_repay_credit(self):
        create_user_request = CreateUserRequest(username="Mm1ax1019", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Mm1ax1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()
        credit_request = CreditRequest(accountId=account_response.id, amount=5000, termMonths=12)
        credit_response = CreditRequester(
            request_spec=RequestSpecs.auth_headers(username="Mm1ax1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post(credit_request)

        repay_request = RepayCreditRequest(creditId=credit_response.creditId, accountId=account_response.id, amount=credit_response.balance)

        repay_response = RepayCreditRequester(
            request_spec=RequestSpecs.auth_headers(username="Mm1ax1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok()
        ).post(repay_request)

        assert repay_response.amountDeposited == credit_response.balance

    def test_repay_credit_negative_amount(self):
        create_user_request = CreateUserRequest(username="Mmx1019", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Mmx1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        credit_request = CreditRequest(accountId=account_response.id, amount=5000, termMonths=12)
        credit_response = CreditRequester(
            request_spec=RequestSpecs.auth_headers(username="Mmx1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post(credit_request)


        repay_request = RepayCreditRequest(
            creditId=credit_response.creditId,
            accountId=account_response.id,
            amount=-1000
        )

        repay_response = RepayCreditRequester(
            request_spec=RequestSpecs.auth_headers(username="Mmx1019", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_bad()
        ).post(repay_request)