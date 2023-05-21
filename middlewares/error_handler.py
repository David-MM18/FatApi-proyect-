from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import FastAPI

class Error_Handler(BaseHTTPMiddleware):
    def __init__(self, app: FastAPI) ->None
        super().__init__(app, distpatch)