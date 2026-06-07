import pytest
from src.main.api.generation.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestCreditEndpoint:
    def test_credit_endpoint(self, api_manager):
        create_user_request = RandomModelGenerator.generate(CreateUserRequest)
        create_user_request.role = "ROLE_CREDIT_SECRET"
        api_manager.admin_steps.create_user(create_user_request)
        create_response = api_manager.user_steps.create_account(create_user_request)


        credit_response = api_manager.user_steps.credit_get(
            create_user_request=create_user_request,
            account_id=create_response.id,
            amount=5000,
            term_months=12
        )


        assert credit_response is not None
        assert credit_response.amount == 5000
        assert credit_response.termMonths == 12
        assert credit_response.balance == 5000.0
        assert credit_response.creditId is not None
        assert credit_response.id is not None

    def test_credit_endpoint_unauthorized_role(self, api_manager):
        create_user_request = RandomModelGenerator.generate(CreateUserRequest)
        create_user_request.role = "ROLE_USER"
        api_manager.admin_steps.create_user(create_user_request)
        create_response = api_manager.user_steps.create_account(create_user_request)
        with pytest.raises(Exception):
            api_manager.user_steps.credit_get(
                create_user_request=create_user_request,
                account_id=create_response.id,
                amount=5000,
                term_months=12
            )