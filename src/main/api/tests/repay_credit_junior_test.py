import pytest
import requests
from requests import post

@pytest.mark.api
class TestRepayCreditJunior:
    def test_repay_credit_junior(self):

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
                "username": "T2anyaaa9003",
                "password": "Pas!sw0rd",
                "role": "ROLE_CREDIT_SECRET"
            },
            headers={
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200


        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "T2anyaaa9003",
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

        get_credit_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json={
                "accountId": account_id,
                "amount": 5000,
                "termMonths": 12},
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        credit_id = get_credit_response.json().get("creditId")
        amount = get_credit_response.json().get("amount")

        assert get_credit_response.status_code == 201

        repay_credit_response = post(
            url="http://localhost:4111/api/credit/repay",
            json={
                "creditId": credit_id,
                "accountId": account_id,
                "amount": amount
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert repay_credit_response.status_code == 200

    def test_repay_credit_invalid_junior(self):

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
                "username": "T2anyaaa03",
                "password": "Pas!sw0rd",
                "role": "ROLE_CREDIT_SECRET"
            },
            headers={
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200


        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "T2anyaaa03",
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

        get_credit_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json={
                "accountId": account_id,
                "amount": 5000,
                "termMonths": 12},
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        credit_id = get_credit_response.json().get("creditId")
        amount = get_credit_response.json().get("amount")

        assert get_credit_response.status_code == 201

        repay_credit_response = post(
            url="http://localhost:4111/api/credit/repay",
            json={
                "creditId": credit_id,
                "accountId": account_id
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert repay_credit_response.status_code == 400