import pytest
from src.main.api.generation.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestRepayCredit:
    def test_repay_credit(self, api_manager):
        create_user_request = RandomModelGenerator.generate(CreateUserRequest)
        create_user_request.role = "ROLE_CREDIT_SECRET"
        api_manager.admin_steps.create_user(create_user_request)

        create_response = api_manager.user_steps.create_account(create_user_request)
        assert create_response.balance == 0

        credit_response = api_manager.user_steps.credit_get(
            create_user_request=create_user_request,
            account_id=create_response.id,
            amount=5000,
            term_months=12
        )

        repay_response = api_manager.user_steps.repay_credit(
            create_user_request=create_user_request,
            credit_id=credit_response.creditId,
            account_id=create_response.id,
            amount=credit_response.amount
        )

        assert repay_response is not None


    def test_repay_credit_unauthorized(self, api_manager):
        create_user_request = RandomModelGenerator.generate(CreateUserRequest)
        create_user_request.role = "ROLE_USER"

        api_manager.admin_steps.create_user(create_user_request)
        create_response = api_manager.user_steps.create_account(create_user_request)


        with pytest.raises(Exception):
            api_manager.user_steps.repay_credit(
                create_user_request=create_user_request,
                credit_id=1,
                account_id=create_response.id,
                amount=5000
        )