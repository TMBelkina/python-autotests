import pytest



@pytest.mark.api
class TestDepositAccount:
   def test_deposit_account(self, api_manager, create_user_request):
        create_user_request.role = "ROLE_USER"
        create_response = api_manager.user_steps.create_account(create_user_request)

        assert create_response.balance == 0

        deposit_response = api_manager.user_steps.deposite_account(
            create_user_request=create_user_request,
            account_id=create_response.id,
            amount=1000.5
        )

        assert deposit_response.id == create_response.id
        assert deposit_response.balance == 1000.5

   def test_deposit_invalid_account_id(self, api_manager, create_user_request):
       api_manager.user_steps.create_account(create_user_request)
       with pytest.raises(Exception):
           api_manager.user_steps.deposite_account(
               create_user_request=create_user_request,
               account_id=999999,
               amount=1000.5
           )