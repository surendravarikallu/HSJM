from unittest import TestCase
from unittest.mock import Mock
from .middleware import LatencyLoggingMiddleware

class MiddlewareTests(TestCase):
    def test_middleware_call(self):
        get_response = Mock(return_value="mock_resp")
        middleware = LatencyLoggingMiddleware(get_response)
        request = Mock(path="/test")
        resp = middleware(request)
        self.assertEqual(resp, "mock_resp")
