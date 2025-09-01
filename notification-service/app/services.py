import logging
from enum import Enum
from typing import Dict

logger = logging.getLogger("notification-service")
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")


class NotificationChannel(str, Enum):
    CONSOLE = "console"
    EMAIL = "email"
    SMS = "sms"


class BaseNotifier:
    def send(self, user_identifier: str, message: str, metadata: Dict[str, str]) -> None:
        raise NotImplementedError


class ConsoleNotifier(BaseNotifier):
    def send(self, user_identifier: str, message: str, metadata: Dict[str, str]) -> None:
        logger.info(f"[CONSOLE] To: {user_identifier} | {message}")


class EmailNotifier(BaseNotifier):
    def send(self, user_identifier: str, message: str, metadata: Dict[str, str]) -> None:
        subject = metadata.get("subject", "Notification")
        logger.info(f"[EMAIL] To: {user_identifier} | {message} | Subject: {subject}")


class SMSNotifier(BaseNotifier):
    def send(self, user_identifier: str, message: str, metadata: Dict[str, str]) -> None:
        provider = metadata.get("provider", "MockSMS")
        logger.info(f"[SMS] To: {user_identifier} | {message} | Provider: {provider}")


class NotificationService:
    def __init__(self) -> None:
        self._handlers = {
            NotificationChannel.CONSOLE: ConsoleNotifier(),
            NotificationChannel.EMAIL: EmailNotifier(),
            NotificationChannel.SMS: SMSNotifier(),
        }

    def send_notification(
        self, user_identifier: str, message: str, channel: NotificationChannel, metadata: Dict[str, str]
    ) -> None:
        handler = self._handlers.get(channel)
        if handler is None:
            raise ValueError(f"Unsupported channel: {channel}")
        handler.send(user_identifier=user_identifier, message=message, metadata=metadata) 