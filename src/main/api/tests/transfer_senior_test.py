import pytest





@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account(self, api_manager, create_user_request):
        create_user_request.role = "ROLE_USER"
        create_response_first = api_manager.user_steps.create_account(create_user_request)

        create_response_second = api_manager.user_steps.create_account(create_user_request)

        deposit_response = api_manager.user_steps.deposite_account(
            create_user_request=create_user_request,
            account_id=create_response_first.id,
            amount=1000.5
        )

        transfer_response = api_manager.user_steps.transfer_account(
            create_user_request=create_user_request,
            from_account_id=create_response_first.id,
            to_account_id=create_response_second.id,
            amount=500.0
        )

        assert transfer_response.fromAccountId == create_response_first.id
        assert transfer_response.toAccountId == create_response_second.id

    def test_transfer_to_invalid_account(self, api_manager, create_user_request):
        create_response = api_manager.user_steps.create_account(create_user_request)
        api_manager.user_steps.deposite_account(
            create_user_request=create_user_request,
            account_id=create_response.id,
            amount=1000.0
        )

        with pytest.raises(Exception):
            api_manager.user_steps.transfer_account(
                create_user_request=create_user_request,
                from_account_id=create_response.id,
                to_account_id=999999,
                amount=100.0
            )

