"""Главный модуль для запуска приложения."""
import logging
import pandas as pd
from src.utils import setup_logging, load_transactions, create_sample_data
from src.views import main_page
from src.services import investment_bank
from src.reports import spending_by_category


def main():
    """Основная функция приложения."""
    print("=== ЗАПУСК ПРОГРАММЫ ===")
    setup_logging()
    logger = logging.getLogger(__name__)

    try:
        # 1. Создаем или загружаем данные
        print("1. Подготовка данных...")
        create_sample_data("data/sample_transactions.xlsx")
        transactions = load_transactions("data/sample_transactions.xlsx")
        print(f"   Загружено транзакций: {len(transactions)}")

        # 2. Главная страница
        print("2. Генерация главной страницы...")
        result = main_page(transactions, "2024-01-15 14:30:00")
        print(f"   Приветствие: {result['greeting']}")
        print(f"   Карт обработано: {len(result['cards'])}")
        print(f"   Топ транзакций: {len(result['top_transactions'])}")
        print(f"   Курсы валют: {len(result['currency_rates'])}")
        print(f"   Цены акций: {len(result['stock_prices'])}")

        # 3. Сервис Инвесткопилка
        print("3. Расчет инвесткопилки...")
        invest_amount = investment_bank(
            month="2024-01",
            transactions=transactions.to_dict('records'),
            limit=50
        )
        print(f"   Сумма для инвесткопилки: {invest_amount} руб.")

        # 4. Отчет по категории
        print("4. Формирование отчета...")
        category_report = spending_by_category(
            transactions=transactions,
            category="Супермаркеты",
            date="2024-01-15"
        )
        print(f"   Найдено транзакций: {len(category_report)}")

        print("=== ПРОГРАММА УСПЕШНО ЗАВЕРШЕНА ===")

    except Exception as e:
        print(f"!!! ОШИБКА: {e}")
        logger.error(f"Ошибка в приложении: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
