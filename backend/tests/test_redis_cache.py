from fakeredis import FakeRedis

from quantmind.storage.redis_cache import (
    RedisCache,
)


class TestRedisCache(
    RedisCache,
):

    def __init__(
        self,
    ):

        self.client = FakeRedis(
            decode_responses=True,
        )


def test_set_and_get():

    cache = TestRedisCache()

    result = cache.set(
        "key",
        {
            "value": 42,
        },
    )

    assert result is True

    value = cache.get(
        "key",
    )

    assert value == {
        "value": 42,
    }


def test_delete():

    cache = TestRedisCache()

    cache.set(
        "key",
        "value",
    )

    assert (
        cache.delete(
            "key",
        )
        is True
    )

    assert (
        cache.get(
            "key",
        )
        is None
    )


def test_exists():

    cache = TestRedisCache()

    cache.set(
        "key",
        "value",
    )

    assert (
        cache.exists(
            "key",
        )
        is True
    )


def test_increment():

    cache = TestRedisCache()

    assert (
        cache.increment(
            "counter",
        )
        == 1
    )

    assert (
        cache.increment(
            "counter",
            amount=2,
        )
        == 3
    )


def test_clear():

    cache = TestRedisCache()

    cache.set(
        "a",
        1,
    )

    cache.set(
        "b",
        2,
    )

    cache.clear()

    assert (
        cache.exists(
            "a",
        )
        is False
    )

    assert (
        cache.exists(
            "b",
        )
        is False
    )


def test_health_check():

    cache = TestRedisCache()

    health = (
        cache.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )

    assert (
        health["backend"]
        == "redis"
    )
