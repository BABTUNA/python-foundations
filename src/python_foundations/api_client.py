"""A small requests-based client with pagination and error handling."""

import requests


class ApiError(RuntimeError):
    pass


class ApiClient:
    def __init__(self, base_url, timeout=5, session=None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = session or requests.Session()

    def get(self, path, params=None):
        url = f"{self.base_url}/{path.lstrip('/')}"
        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
        except requests.Timeout as exc:
            raise ApiError(f"request timed out after {self.timeout} seconds") from exc
        except requests.RequestException as exc:
            raise ApiError(f"request failed: {exc}") from exc

        try:
            return response.json()
        except ValueError as exc:
            raise ApiError("server returned invalid JSON") from exc

    def iter_pages(self, path, params=None, page_size=50):
        page = 1
        while True:
            page_params = dict(params or {})
            page_params.update({"page": page, "per_page": page_size})
            payload = self.get(path, page_params)
            items = payload.get("items")
            if not isinstance(items, list):
                raise ApiError("response must contain an items list")
            if not items:
                return
            yield items
            if len(items) < page_size:
                return
            page += 1

    def get_all(self, path, params=None, page_size=50):
        records = []
        for page in self.iter_pages(path, params, page_size):
            records.extend(page)
        return records

    def close(self):
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
