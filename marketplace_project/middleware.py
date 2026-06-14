import time
import logging

logger = logging.getLogger(__name__)

class LatencyLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        response = self.get_response(request)
        duration = time.time() - start_time
        
        # Log if response latency takes longer than 500ms
        if duration > 0.5:
            logger.warning(f"Slow response for {request.path}: {duration:.2f}s")
            
        return response
