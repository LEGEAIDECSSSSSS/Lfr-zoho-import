import os
import requests


class ZohoClient:
    def __init__(self):
        self.api_domain = os.getenv("ZOHO_API_DOMAIN", "").rstrip("/")
        self.accounts_domain = os.getenv("ZOHO_ACCOUNTS_DOMAIN", "").rstrip("/")
        self.client_id = os.getenv("ZOHO_CLIENT_ID")
        self.client_secret = os.getenv("ZOHO_CLIENT_SECRET")
        self.refresh_token = os.getenv("ZOHO_REFRESH_TOKEN")
        if not all([self.api_domain, self.accounts_domain, self.client_id,
                    self.client_secret, self.refresh_token]):
            raise RuntimeError("Missing Zoho settings. Check local .env.")
        self.session = requests.Session()
        token = self._get_access_token()
        self.session.headers.update({
            "Authorization": f"Zoho-oauthtoken {token}",
            "Content-Type": "application/json",
        })

    def _get_access_token(self):
        response = requests.post(
            f"{self.accounts_domain}/oauth/v2/token",
            data={
                "refresh_token": self.refresh_token,
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "grant_type": "refresh_token",
            },
            timeout=30,
        )
        response.raise_for_status()
        token = response.json().get("access_token")
        if not token:
            raise RuntimeError("Zoho did not return an access token.")
        return token

    def lead_exists(self, value, search_type):
        if search_type not in {"email", "phone"}:
            raise ValueError("Search type must be email or phone.")
        response = self.session.get(
            f"{self.api_domain}/crm/v8/Leads/search",
            params={search_type: value}, timeout=30,
        )
        if response.status_code == 204:
            return False
        response.raise_for_status()
        return bool(response.json().get("data"))

    def create_lead(self, lead):
        response = self.session.post(
            f"{self.api_domain}/crm/v8/Leads",
            json={"data": [lead]}, timeout=30,
        )
        response.raise_for_status()
        item = (response.json().get("data") or [{}])[0]
        if item.get("status") != "success":
            raise RuntimeError(f"Zoho rejected lead: {item}")
        return item.get("details", {}).get("id", "")