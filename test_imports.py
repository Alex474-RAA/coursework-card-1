print("=== ТЕСТ ИМПОРТОВ ===")

try:
    from src.utils import setup_logging, create_sample_data
    print("✓ Utils imported")
except Exception as e:
    print(f"✗ Utils error: {e}")

try:
    from src.views import main_page
    print("✓ Views imported")
except Exception as e:
    print(f"✗ Views error: {e}")

try:
    from src.services import investment_bank
    print("✓ Services imported")
except Exception as e:
    print(f"✗ Services error: {e}")

try:
    from src.reports import spending_by_category
    print("✓ Reports imported")
except Exception as e:
    print(f"✗ Reports error: {e}")

print("=== ТЕСТ ЗАВЕРШЕН ===")
