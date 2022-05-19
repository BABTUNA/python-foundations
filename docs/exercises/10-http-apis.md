# HTTP APIs with Requests

`ApiClient` centralizes a base URL, timeout, session, status checking, JSON
decoding, and page iteration.

1. Pass query parameters through Requests instead of building them into a URL.
2. Set a finite timeout for every network call.
3. Translate Requests failures into a small application exception.
4. Reject successful responses that do not contain valid JSON.
5. Fetch pages lazily and stop on an empty or short page.
6. Close the shared session with a context manager.

Do not retry every request automatically; some operations are not safe to send
twice.
