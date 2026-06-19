import requests
import os
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)

SLACK_WEBHOOK_URL = os.environ.get("SLACK_WEBHOOK_URL", "")
_SLACK_CODE_FENCE = chr(96) * 3  # Slack 코드 블록 마커: 
