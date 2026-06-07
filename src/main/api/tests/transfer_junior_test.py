import pytest
import requests

@pytest.mark.api
class TestTransferJunior:
    def test_transfer_junior(self):

        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json"
            }
        )

        admin_token = login_admin_response.json().get("token")

        assert login_admin_response.status_code == 200

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "Tanya5003",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200

        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "Tanya5003",
                "password": "Pas!sw0rd"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json"
            }
        )

        user_token = login_user_response.json().get("token")

        assert login_user_response.status_code == 200

        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {user_token}"}
        )

        account_id = create_account_response.json().get("id")

        assert create_account_response.status_code == 201

        deposit_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id,
                "amount": 2000
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert deposit_response.status_code == 200


        balance = deposit_response.json().get("balance")
        assert balance == 2000

        create_account_second_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {user_token}"}
        )
        account_second_id = create_account_second_response.json().get("id")

        assert create_account_second_response.status_code == 201

        transfer_response = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": account_id,
                "toAccountId": account_second_id,
                "amount": 500.75

            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"}
        )

        assert transfer_response.status_code == 200

    def test_transfer_invalid_junior(self):
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json"
            }
        )

        admin_token = login_admin_response.json().get("token")

        assert login_admin_response.status_code == 200

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "Maaxxa12403",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200

        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "Maaxxa12403",
                "password": "Pas!sw0rd"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json"
            }
        )

        user_token = login_user_response.json().get("token")

        assert login_user_response.status_code == 200

        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {user_token}"}
        )

        account_id = create_account_response.json().get("id")

        assert create_account_response.status_code == 201

        deposit_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id,
                "amount": 2000
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert deposit_response.status_code == 200

        balance = deposit_response.json().get("balance")
        assert balance == 2000

        create_account_second_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {user_token}"}
            )
        account_second_id = create_account_second_response.json().get("id")

        assert create_account_second_response.status_code == 201

        transfer_response = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": account_id,
                "toAccountId": account_second_id,
                "amount": 400

            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"}
        )

        assert transfer_response.status_code == 400


