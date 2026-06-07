from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.deposit_account_requests_middle import DepositAccountRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.specs.requests_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposite_account(self, create_user_request: CreateUserRequest, account_id: int, amount: float):
        deposit_request = DepositAccountRequest(accountId=account_id, amount=amount)
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def transfer_account(self, create_user_request: CreateUserRequest, from_account_id: int, to_account_id: int, amount: float):
        transfer_request = TransferRequest(fromAccountId=from_account_id, toAccountId=to_account_id, amount=amount)
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def credit_get(self, create_user_request: CreateUserRequest, account_id: int, amount: float, term_months: int):
        credit_request = CreditRequest(
            accountId=account_id,
            amount=amount,
            termMonths=term_months
        )
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_ENDPOINT,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def repay_credit(self, create_user_request: CreateUserRequest, credit_id: int, account_id: int, amount: float):
        repay_request = RepayCreditRequest(
            creditId=credit_id,
            accountId=account_id,
            amount=amount
        )
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_ok()
        ).post(repay_request)
        return response