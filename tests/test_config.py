from src.config import load_config


def test_load_config_reads_tickers_and_benchmark():
    config = load_config()
    assert config.data.benchmark in config.data.tickers
    assert 15 <= len(config.data.tickers) <= 20


def test_load_config_stress_periods_parsed():
    config = load_config()
    names = {p.name for p in config.backtest.stress_periods}
    assert "covid_crash" in names
    assert "year_2022_drawdown" in names


def test_load_config_risk_confidence_levels():
    config = load_config()
    assert 0.95 in config.risk.confidence_levels
    assert 0.99 in config.risk.confidence_levels
