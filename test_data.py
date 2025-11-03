print("=== ТЕСТ СОЗДАНИЯ ДАННЫХ ===")

try:
    from src.utils import create_sample_data

    print("✓ Импорт прошел")

    print("Создаем тестовые данные...")
    create_sample_data("data/test_sample.xlsx")
    print("✓ Данные созданы успешно")

except Exception as e:
    print(f"✗ Ошибка: {e}")
    import traceback

    traceback.print_exc()

print("=== ТЕСТ ЗАВЕРШЕН ===")