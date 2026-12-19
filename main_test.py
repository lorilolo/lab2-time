import unittest
from main import check_time, find_time


class TestTime(unittest.TestCase):

    # Проверка правильного времени
    def test_correct_time(self):
        self.assertTrue(check_time("12:30:45"))

    # Проверка начала суток
    def test_start_day(self):
        self.assertTrue(check_time("00:00:00"))

    # Проверка конца суток
    def test_end_day(self):
        self.assertTrue(check_time("23:59:59"))

    # Проверка времени с ведущими нулями
    def test_zero_time(self):
        self.assertTrue(check_time("09:05:03"))

    # Проверка неправильных часов
    def test_wrong_hours(self):
        self.assertFalse(check_time("24:00:00"))

    # Проверка неправильных минут
    def test_wrong_minutes(self):
        self.assertFalse(check_time("12:60:00"))

    # Проверка неправильных секунд
    def test_wrong_seconds(self):
        self.assertFalse(check_time("12:30:60"))

    # Проверка одной цифры в часах
    def test_short_hours(self):
        self.assertFalse(check_time("9:30:45"))

    # Проверка неправильного разделителя
    def test_wrong_separator(self):
        self.assertFalse(check_time("12-30-45"))

    # Проверка времени без секунд
    def test_no_seconds(self):
        self.assertFalse(check_time("12:30"))

    # Проверка пустой строки
    def test_empty_string(self):
        self.assertFalse(check_time(""))

    # Проверка обычного текста
    def test_letters(self):
        self.assertFalse(check_time("abcdef"))

    # Поиск нескольких значений времени
    def test_find_time(self):
        text = "Подъем в 07:30:00, завтрак в 08:00:00"

        result = find_time(text)

        self.assertEqual(result, ["07:30:00", "08:00:00"])

    # Поиск правильного времени среди неправильного
    def test_find_correct_time(self):
        text = "25:00:00 12:30:45 15:70:00"

        result = find_time(text)

        self.assertEqual(result, ["12:30:45"])

    # Проверка отсутствия времени
    def test_not_found(self):
        text = "Здесь нет времени"

        result = find_time(text)

        self.assertEqual(result, [])

    # Проверка лишних цифр
    def test_extra_digits(self):
        text = "112:30:45 12:30:456"

        result = find_time(text)

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()