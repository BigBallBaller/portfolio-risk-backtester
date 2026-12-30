"""Typed loader for config.yaml -- the single source of truth for project settings."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = REPO_ROOT / "config.yaml"


@dataclass(frozen=True)
class DataConfig:
    tickers: list[str]
    benchmark: str
    start_date: str
    end_date: str
    min_history_days: int
    cache_dir: Path


@dataclass(frozen=True)
class PortfolioConfig:
    max_weight_per_asset: float | None
    risk_free_rate_annual: float


@dataclass(frozen=True)
class StressPeriod:
    name: str
    start: str
    end: str


@dataclass(frozen=True)
class BacktestConfig:
    rebalance_frequency: str
    lookback_window_days: int
    transaction_cost_bps: float
    stress_periods: list[StressPeriod]


@dataclass(frozen=True)
class RiskConfig:
    confidence_levels: list[float]
    monte_carlo_simulations: int


@dataclass(frozen=True)
class VolatilityConfig:
    garch_target: str


@dataclass(frozen=True)
class Config:
    seed: int
    data: DataConfig
    portfolios: PortfolioConfig
    backtest: BacktestConfig
    risk: RiskConfig
    volatility: VolatilityConfig


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> Config:
    """Read config.yaml and return a typed, immutable Config."""
    raw = yaml.safe_load(path.read_text())

    data_raw = raw["data"]
    data = DataConfig(
        tickers=list(data_raw["tickers"]),
        benchmark=data_raw["benchmark"],
        start_date=data_raw["start_date"],
        end_date=data_raw["end_date"],
        min_history_days=data_raw["min_history_days"],
        cache_dir=REPO_ROOT / data_raw["cache_dir"],
    )

    portfolios = PortfolioConfig(**raw["portfolios"])

    backtest_raw = raw["backtest"]
    stress_periods = [
        StressPeriod(name=name, start=period["start"], end=period["end"])
        for name, period in backtest_raw["stress_periods"].items()
    ]
    backtest = BacktestConfig(
        rebalance_frequency=backtest_raw["rebalance_frequency"],
        lookback_window_days=backtest_raw["lookback_window_days"],
        transaction_cost_bps=backtest_raw["transaction_cost_bps"],
        stress_periods=stress_periods,
    )

    risk = RiskConfig(**raw["risk"])
    volatility = VolatilityConfig(**raw["volatility"])

    return Config(
        seed=raw["seed"],
        data=data,
        portfolios=portfolios,
        backtest=backtest,
        risk=risk,
        volatility=volatility,
    )
