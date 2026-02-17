def divide(a, b):
    """Деление с улучшенной обработкой ошибок"""
    if b == 0:
        return "Ошибка: деление на ноль"
    try:
        result = a / b
        # Округляем до 2 знаков для удобства
        return round(result, 2)
    except Exception as e:
        return f"Ошибка при делении: {e}"