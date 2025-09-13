# CORS headers and whitelisting for the library
import os
from pathlib import Path
from dotenv import load_dotenv

# Default CORS headers and whitelist
SERVICE_CORS_HEADERS = [
    'Access-Control-Allow-Origin',
    'Access-Control-Allow-Methods',
    'Access-Control-Allow-Headers',
    'Access-Control-Allow-Credentials',
] + os.environ.get('CORS_EXTRA_HEADERS', '').split(',')

SERVICE_CORS_WHITELIST = [
    'http://localhost',
    'http://127.0.0.1',
] + os.environ.get('CORS_EXTRA_WHITELIST', '').split(',')
