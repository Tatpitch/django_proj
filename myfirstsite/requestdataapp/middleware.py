from django.http import HttpResponse, HttpRequest
import time


def set_useragent_on_request_middleware(get_response):
    print("Initial call")
    def middleware(request: HttpRequest):
        print("Before get response")
        # модификация запроса
        request.user_agent = request.META["HTTP_USER_AGENT"]
        response = get_response(request)
        print("After get response")
        return response
    return middleware


class CountRequestsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.requests_count = 0
        self.responses_count = 0
        self.exceptions_count = 0

    def __call__(self, request: HttpRequest):
        self.requests_count += 1
        print("requests_count:", self.requests_count)
        response = self.get_response(request)
        self.responses_count += 1
        print("respones_count:", self.responses_count)
        return response

    def process_exception(self, request: HttpRequest, exception: Exception):
        self.exceptions_count += 1
        print("got", self.exceptions_count, "exceptions so far")

class TrottlingMiddleware:
    """
    класс middleware для контроля частоты запросов с одного ip адреса
    """
    def __init__(self, get_response):
        self.get_response = get_response
        self.request_time = {}

    def __call__(self, request: HttpRequest):
        ip_request = request.META.get("REMOTE_ADDR")
        current_time = int(time.time())
        if ip_request in self.request_time:
            last_request_time = self.request_time[ip_request]
            # ограничение на 1 запрос в 7 сек
            # if current_time - last_request_time < 7:
            #     return HttpResponse("Очень частые запросы. повторить через 7 cек")
        self.request_time[ip_request] = current_time
        return self.get_response(request)