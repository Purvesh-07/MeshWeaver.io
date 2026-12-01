import ssl
import time

TLS_MIN_VERSION = ssl.TLSVersion.TLSv1_2


class ReplayGuard:
    """
    Prevent replay attacks by tracking recently seen
    message IDs and rejecting duplicates.
    """

    def __init__(self, window_seconds=60):
        self.window_seconds = window_seconds
        self.seen = {}
        self.total_messages = 0
        self.replay_attempts = 0

    def allow(self, message_id):
        self.total_messages += 1

        now = time.time()

        expired = [
            mid
            for mid, ts in self.seen.items()
            if now - ts > self.window_seconds
        ]

        for mid in expired:
            del self.seen[mid]

        if message_id in self.seen:
            self.replay_attempts += 1
            return False

        self.seen[message_id] = now
        return True

    def statistics(self):
        return {
            "tracked_ids": len(self.seen),
            "processed_messages": self.total_messages,
            "replay_attempts": self.replay_attempts,
        }


class RateLimiter:
    """
    Per-source request limiter.
    """

    def __init__(self, limit=5, period=60):
        self.limit = limit
        self.period = period
        self.events = {}

        self.allowed_requests = 0
        self.blocked_requests = 0

    def allow(self, source):
        now = time.time()

        history = self.events.setdefault(source, [])

        history[:] = [
            ts
            for ts in history
            if now - ts < self.period
        ]

        if len(history) >= self.limit:
            self.blocked_requests += 1
            return False

        history.append(now)
        self.allowed_requests += 1
        return True

    def statistics(self):
        return {
            "tracked_sources": len(self.events),
            "allowed_requests": self.allowed_requests,
            "blocked_requests": self.blocked_requests,
        }

    def get_source_stats(self, source):
        history = self.events.get(source, [])

        return {
            "source": source,
            "requests": len(history),
            "limit": self.limit,
            "period": self.period,
        }


def create_server_context():
    """
    TLS context for server-side sockets.
    """
    ctx = ssl.create_default_context(
        ssl.Purpose.CLIENT_AUTH
    )

    ctx.minimum_version = TLS_MIN_VERSION

    try:
        ctx.options |= ssl.OP_NO_SSLv2
        ctx.options |= ssl.OP_NO_SSLv3
    except AttributeError:
        pass

    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    return ctx


def create_client_context():
    """
    TLS context for client-side sockets.
    """
    ctx = ssl.create_default_context(
        ssl.Purpose.SERVER_AUTH
    )

    ctx.minimum_version = TLS_MIN_VERSION

    try:
        ctx.options |= ssl.OP_NO_SSLv2
        ctx.options |= ssl.OP_NO_SSLv3
    except AttributeError:
        pass

    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    return ctx


def tls_info():
    return {
        "minimum_tls_version": str(TLS_MIN_VERSION),
        "hostname_check": False,
        "certificate_validation": False,
    }