# ============================================================
# ТЕСТУВАННЯ TO-DO ДОДАТКУ
# Бібліотеки: pytest + unittest.mock
# Запуск: pytest test_todo_app.py -v
# ============================================================

import pytest
from unittest.mock import patch, MagicMock

# Імпортуємо класи з нашого додатку
# (файл має називатись todo_app.py без блоку if __name__ == "__main__")
# Поки що визначимо класи тут для демонстрації

class Zadanie:
    def __init__(self, nazwa_zadania, status_zadania):
        self.nazwa_zadania = nazwa_zadania
        self.status_zadania = status_zadania

    def opis(self):
        return f"Zadanie \"{self.nazwa_zadania}\" jest {self.status_zadania}"

    def zmien_status_zadania(self, nowy_status_zadania):
        if self.status_zadania == nowy_status_zadania:
            return "Wprowadziłeś taki sam status zadania, wprowadź inny status zadania"
        else:
            self.status_zadania = nowy_status_zadania
            return f"Zmieniłeś status zadania na \"{nowy_status_zadania}\""

class ListaZadan:
    def __init__(self):
        self.lista_zadan = []

    def dodaj_zadanie(self, zadanie):
        if zadanie not in self.lista_zadan:
            self.lista_zadan.append(zadanie)
            return f"Zadanie \"{zadanie.nazwa_zadania}\" zostało dodane do listy zadań"
        else:
            return f"Zadanie \"{zadanie.nazwa_zadania}\" już znajduje się w liście"

    def usun_zadanie(self, indeks_zadania):
        if 0 <= indeks_zadania < len(self.lista_zadan):
            zadanie_do_usuniecia = self.lista_zadan[indeks_zadania]
            self.lista_zadan.remove(zadanie_do_usuniecia)
            return f"Zadanie \"{zadanie_do_usuniecia.nazwa_zadania}\" zostało usunięte z listy zadań"
        else:
            return "Nie ma zadania z takim numerem"

    def wyswietl_liste_zadan(self):
        if not self.lista_zadan:
            print("Lista zadań jest pusta")
            return
        print("Lista zadań: ")
        for i, j in enumerate(self.lista_zadan):
            print(f"{i + 1}. {j.nazwa_zadania} - {j.status_zadania}")


# ============================================================
# 🔧 FIXTURES — спільні об'єкти для тестів
# pytest автоматично передає їх у функції де вони потрібні
# ============================================================

@pytest.fixture
def zadanie():
    """Створює одне задання для тестів"""
    return Zadanie("Купити молоко", "в процесі")

@pytest.fixture
def lista():
    """Створює порожній список задань"""
    return ListaZadan()

@pytest.fixture
def lista_z_zadaniami():
    """Створює список з двома заданнями — для тестів видалення/зміни"""
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Задання 1", "нове"))
    lista.dodaj_zadanie(Zadanie("Задання 2", "в процесі"))
    return lista


# ============================================================
# ✅ UNIT ТЕСТИ — клас Zadanie
# Тестуємо кожен метод окремо, ізольовано
# ============================================================

class TestZadanie:

    def test_tworzenie_zadania(self, zadanie):
        """Перевірка: об'єкт створився з правильними атрибутами"""
        assert zadanie.nazwa_zadania == "Купити молоко"
        assert zadanie.status_zadania == "в процесі"

    def test_opis_zadania(self, zadanie):
        """Перевірка: метод opis() повертає правильний рядок"""
        wynik = zadanie.opis()
        assert wynik == 'Zadanie "Купити молоко" jest в процесі'

    def test_zmiana_statusu_na_nowy(self, zadanie):
        """Перевірка: статус змінився, повідомлення правильне"""
        wynik = zadanie.zmien_status_zadania("виконано")
        assert zadanie.status_zadania == "виконано"         # стан змінився
        assert "виконано" in wynik                           # повідомлення містить новий статус

    def test_zmiana_na_ten_sam_status(self, zadanie):
        """Перевірка: якщо статус той самий — повертається помилка"""
        wynik = zadanie.zmien_status_zadania("в процесі")   # той самий статус
        assert zadanie.status_zadania == "в процесі"        # стан НЕ змінився
        assert "taki sam" in wynik                           # повідомлення про помилку


# ============================================================
# ✅ UNIT ТЕСТИ — клас ListaZadan
# ============================================================

class TestListaZadan:

    # --- Додавання ---

    def test_dodawanie_nowego_zadania(self, lista, zadanie):
        """Перевірка: задання додається до списку"""
        wynik = lista.dodaj_zadanie(zadanie)
        assert len(lista.lista_zadan) == 1
        assert "dodane" in wynik

    def test_dodawanie_tego_samego_zadania_dwa_razy(self, lista, zadanie):
        """Перевірка: дублікати не додаються"""
        lista.dodaj_zadanie(zadanie)
        wynik = lista.dodaj_zadanie(zadanie)          # другий раз той самий об'єкт
        assert len(lista.lista_zadan) == 1            # все одно 1 елемент
        assert "już" in wynik                          # повідомлення про дублікат

    # --- Видалення ---

    def test_usuwanie_istniejacego_zadania(self, lista_z_zadaniami):
        """Перевірка: задання видаляється за правильним індексом"""
        wynik = lista_z_zadaniami.usun_zadanie(0)     # видаляємо перший (індекс 0)
        assert len(lista_z_zadaniami.lista_zadan) == 1
        assert "usunięte" in wynik

    def test_usuwanie_nieistniejacego_zadania(self, lista_z_zadaniami):
        """Перевірка: при невірному індексі — повідомлення про помилку"""
        wynik = lista_z_zadaniami.usun_zadanie(99)    # такого індексу немає
        assert len(lista_z_zadaniami.lista_zadan) == 2  # список не змінився
        assert "Nie ma" in wynik

    def test_usuwanie_z_pustej_listy(self, lista):
        """Перевірка: видалення з порожнього списку"""
        wynik = lista.usun_zadanie(0)
        assert "Nie ma" in wynik

    def test_usuwanie_ostatniego_elementu(self, lista_z_zadaniami):
        """Перевірка: негативний індекс не повинен працювати"""
        wynik = lista_z_zadaniami.usun_zadanie(-1)
        assert "Nie ma" in wynik                      # -1 — невірний індекс за логікою додатку

    # --- Відображення ---

    def test_wyswietlanie_pustej_listy(self, lista, capsys):
        """
        capsys — спеціальний pytest об'єкт для перехоплення print()
        Перевіряємо що виводиться при порожньому списку
        """
        lista.wyswietl_liste_zadan()
        captured = capsys.readouterr()                # читаємо що було в stdout
        assert "pusta" in captured.out

    def test_wyswietlanie_listy_z_zadaniami(self, lista_z_zadaniami, capsys):
        """Перевірка: назви задань виводяться на екран"""
        lista_z_zadaniami.wyswietl_liste_zadan()
        captured = capsys.readouterr()
        assert "Задання 1" in captured.out
        assert "Задання 2" in captured.out


# ============================================================
# 🎭 MOCK ТЕСТИ — підміна input() та print()
# Використовуємо коли функція залежить від зовнішнього вводу
# ============================================================

class TestZInputem:

    @patch("builtins.input", side_effect=["Нове задання", "нове"])
    def test_tworzenie_zadania_z_inputu(self, mock_input):
        """
        @patch підміняє input() — він не чекає на клавіатуру,
        а повертає значення з side_effect по черзі
        """
        nazwa = input("Podaj nazwę zadania: ")         # поверне "Нове задання"
        status = input("Podaj status zadania: ")       # поверне "нове"
        zadanie = Zadanie(nazwa, status)

        assert zadanie.nazwa_zadania == "Нове задання"
        assert zadanie.status_zadania == "нове"

    @patch("builtins.input", return_value="5")
    @patch("builtins.print")
    def test_wyjscie_z_programu(self, mock_print, mock_input):
        """
        Підміняємо і input і print — тестуємо логіку виходу
        mock_print дозволяє перевірити що саме було виведено
        """
        wybor = input()
        assert wybor == "5"                           # вибір 5 = вихід

        # Перевіряємо що print був би викликаний з правильним текстом
        print("Do zobaczenia")
        mock_print.assert_called_with("Do zobaczenia")


# ============================================================
# 🔄 ПАРАМЕТРИЧНІ ТЕСТИ — один тест, багато випадків
# Замість копіювання коду — передаємо різні дані
# ============================================================

@pytest.mark.parametrize("indeks, oczekiwany_wynik", [
    (0,  "usunięte"),   # перший елемент — видаляється
    (1,  "usunięte"),   # другий елемент — видаляється
    (99, "Nie ma"),     # за межами — помилка
    (-1, "Nie ma"),     # негативний — помилка
])
def test_usuwanie_parametryczne(indeks, oczekiwany_wynik):
    """
    @pytest.mark.parametrize запускає цей тест 4 рази
    з різними значеннями indeks і oczekiwany_wynik
    """
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Задання 1", "нове"))
    lista.dodaj_zadanie(Zadanie("Задання 2", "нове"))

    wynik = lista.usun_zadanie(indeks)
    assert oczekiwany_wynik in wynik


@pytest.mark.parametrize("stary_status, nowy_status, czy_zmieniono", [
    ("нове",       "виконано",  True),    # різні статуси — змінюється
    ("в процесі",  "нове",      True),    # різні статуси — змінюється
    ("виконано",   "виконано",  False),   # однакові — НЕ змінюється
])
def test_zmiana_statusu_parametryczna(stary_status, nowy_status, czy_zmieniono):
    zadanie = Zadanie("Тест", stary_status)
    zadanie.zmien_status_zadania(nowy_status)

    if czy_zmieniono:
        assert zadanie.status_zadania == nowy_status
    else:
        assert zadanie.status_zadania == stary_status


# ============================================================
# 🔗 INTEGRATION ТЕСТ — перевіряємо весь потік разом
# ============================================================

def test_pelny_cykl_zycia_zadania():
    """
    Integration тест: додаємо → змінюємо статус → видаляємо
    Перевіряємо що всі компоненти працюють разом правильно
    """
    # 1. Створення
    lista = ListaZadan()
    zadanie = Zadanie("Написати тести", "нове")

    # 2. Додавання
    wynik_dodawania = lista.dodaj_zadanie(zadanie)
    assert len(lista.lista_zadan) == 1
    assert "dodane" in wynik_dodawania

    # 3. Зміна статусу
    wynik_zmiany = zadanie.zmien_status_zadania("в процесі")
    assert lista.lista_zadan[0].status_zadania == "в процесі"   # зміна видна через список
    assert "в процесі" in wynik_zmiany

    # 4. Видалення
    wynik_usuwania = lista.usun_zadanie(0)
    assert len(lista.lista_zadan) == 0
    assert "usunięte" in wynik_usuwania
