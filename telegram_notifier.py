import requests
import os
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
CHAT_ID   = os.environ.get("TELEGRAM_CHAT_ID", "")
BASE_URL  = f"https://api.telegram.org/bot{BOT_TOKEN}"


def send_telegram_message(text: str) -> bool:
    """텔레그램 채팅에 텍스트 메시지를 전송합니다."""
    if not all([BOT_TOKEN, CHAT_ID]):
        logger.warning("텔레그램 환경변수 미설정")
        return False

    try:
        resp = requests.post(
            f"{BASE_URL}/sendMessage",
            json={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"},
            timeout=10,
        )
        resp.raise_for_status()
        return True
    except requests.RequestException as e:
        logger.error(f"텔레그램 전송 실패: {e}")
        return False


def send_telegram_photo(image_path: str, caption: str = "") -> bool:
    """텔레그램 채팅에 이미지를 전송합니다."""
    if not Path(image_path).exists():
        return send_telegram_message(f"{caption}\n(스크린샷 파일 없음)")

    try:
        with open(image_path, "rb") as f:
            resp = requests.post(
                f"{BASE_URL}/sendPhoto",
                data={"chat_id": CHAT_ID, "caption": caption},
                files={"photo": f},
                timeout=30,
            )
        resp.raise_for_status()
        return True
    except requests.RequestException as e:
        logger.error(f"텔레그램 이미지 전송 실패: {e}")
        return False
