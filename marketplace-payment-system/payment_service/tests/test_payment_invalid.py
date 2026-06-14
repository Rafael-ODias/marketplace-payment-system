from app.domain.payment import payment_strategy_factory


def test_payment_strategy_factory_returns_none_for_invalid_method():
    assert payment_strategy_factory("INVALID") is None
