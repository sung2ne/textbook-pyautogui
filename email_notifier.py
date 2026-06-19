import smtplib
import ssl
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text      import MIMEText
from email.mime.base      import MIMEBase
from email              import encoders
from pathlib            import Path
import logging

logger = logging.getLogger(__name__)

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465   # SSL

SENDER   = os.environ.get("GMAIL_SENDER", "")
PASSWORD = os.environ.get("GMAIL_APP_PASSWORD", "")
RECEIVER = os.environ.get("GMAIL_RECEIVER", "")


def send_email(
    subject: str,
    body: str,
    attachment_path: str | None = None,
) -> bool:
    """Gmail SMTP로 이메일을 전송합니다."""
    if not all([SENDER, PASSWORD, RECEIVER]):
        logger.warning("이메일 환경변수 미설정 (GMAIL_SENDER, GMAIL_APP_PASSWORD, GMAIL_RECEIVER)")
        return False

    msg = MIMEMultipart()
    msg["From"]    = SENDER
    msg["To"]      = RECEIVER
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain", "utf-8"))

    # 첨부파일 추가
    if attachment_path and Path(attachment_path).exists():
        with open(attachment_path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header(
            "Content-Disposition",
            f'attachment; filename="{Path(attachment_path).name}"',
        )
        msg.attach(part)

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
            server.login(SENDER, PASSWORD)
            server.sendmail(SENDER, RECEIVER, msg.as_string())
        logger.info(f"이메일 전송 완료: {subject}")
        return True
    except Exception as e:
        logger.error(f"이메일 전송 실패: {e}")
        return False


def send_email_with_attachment(
    subject: str,
    body: str,
    attachment_path: str,
) -> bool:
    return send_email(subject, body, attachment_path)
