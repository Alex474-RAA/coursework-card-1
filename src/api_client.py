"""Клиент для работы с внешними API."""

import logging
from typing import Dict, List

import requests


def get_currency_rates(currencies: List[str]) -> List[Dict[str, float]]:
    """
    Получает курсы валют от ЦБ РФ.

    Args:
        currencies: Список валют ['USD', 'EUR']

    Returns:
        Список словарей с валютами и курсами
    """
    logger = logging.getLogger(__name__)

    try:
        response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js", timeout=10)
        response.raise_for_status()

        data = response.json()
        rates = []

        for currency in currencies:
            if currency in data["Valute"]:
                rate = data["Valute"][currency]["Value"]
                rates.append({"currency": currency, "rate": round(rate, 2)})

        logger.info(f"Получены курсы для {len(rates)} валют")
        return rates

    except Exception as e:
        logger.error(f"Ошибка получения курсов валют: {e}")
        return []


def get_stock_prices(stocks: List[str]) -> List[Dict[str, float]]:
    """
    Получает цены акций (заглушка).

    Args:
        stocks: Список акций ['AAPL', 'GOOGL']

    Returns:
        Список словарей с акциями и ценами
    """
    logger = logging.getLogger(__name__)

    try:
        # Заглушка - реальные API требуют ключи

        mock_prices = {"AAPL": 150.0, "AMZN": 130.0, "GOOGL": 120.0, "MSFT": 300.0, "TSLA": 200.0}

        prices = []
        for stock in stocks:
            if stock in mock_prices:
                prices.append({"stock": stock, "price": mock_prices[stock]})

        logger.info(f"Получены цены для {len(prices)} акций")
        return prices

    except Exception as e:
        logger.error(f"Ошибка получения цен акций: {e}")
        return []
