from meshweaver.security import ReplayGuard
from meshweaver.security import RateLimiter
from meshweaver.security import create_server_context
from meshweaver.security import create_client_context
from meshweaver.security import tls_info


def test_replay_guard():
    guard = ReplayGuard()

    assert guard.allow("msg1") is True
    assert guard.allow("msg1") is False


def test_rate_limit():
    limiter = RateLimiter(
        limit=2,
        period=60,
    )

    assert limiter.allow("node-a")
    assert limiter.allow("node-a")
    assert not limiter.allow("node-a")


def test_tls_contexts():
    assert create_server_context() is not None
    assert create_client_context() is not None


def test_rate_limiter_statistics():
    limiter = RateLimiter(limit=2, period=60)

    limiter.allow("user1")
    limiter.allow("user1")
    limiter.allow("user1")

    stats = limiter.statistics()

    assert stats["allowed_requests"] == 2
    assert stats["blocked_requests"] == 1


def test_tls_info():
    info = tls_info()

    assert "minimum_tls_version" in info