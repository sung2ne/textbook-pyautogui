import os
from email_notifier    import send_email
from slack_notifier    import send_slack_message
from telegram_notifier import send_telegram_message, send_telegram_photo

CHANNELS = os.environ.get("NOTIFY_CHANNELS", "slack").split(",")
# 예: NOTIFY_CHANNELS=slack,telegram


def notify(title: str, body: str, level: str = "info", screenshot: str | None = None) -> None:
    """설정된 채널 전체에 알림을 보냅니다."""
    if "slack" in CHANNELS:
        send_slack_message(title, body, level=level, screenshot_path=screenshot)

    if "email" in CHANNELS:
        subject = f"[자동화 알림] {title}"
        send_email(subject, f"{title}\n\n{body}", attachment_path=screenshot)

    if "telegram" in CHANNELS:
        msg = f"<b>{title}</b>\n\n{body}"
        if screenshot:
            send_telegram_photo(screenshot, caption=msg)
        else:
            send_telegram_message(msg)
