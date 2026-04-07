"""
pytest test_simple.py
треба завжди — саме pytest знаходить всі функції test_*,
запускає їх і виводить результат.
"""

from todoapp import Zadanie, ListaZadan

# Zadanie.opis()

def test_opis():
    zadanie = Zadanie("Купити хліб", "нове")
    assert zadanie.opis() == 'Zadanie "Купити хліб" jest нове'

# Zadanie.zmien_status_zadania()

def test_zmien_status_na_inny():
    zadanie = Zadanie("Купити хліб", "нове")
    wynik = zadanie.zmien_status_zadania("виконано")
    assert zadanie.status_zadania == "виконано"
    assert "виконано" in wynik

def test_zmien_status_na_ten_sam():
    zadanie = Zadanie("Купити хліб", "нове")
    wynik = zadanie.zmien_status_zadania("нове")
    assert zadanie.status_zadania == "нове"
    assert "taki sam" in wynik

# ListaZadan.dodaj_zadanie()

def test_dodaj_zadanie():
    lista = ListaZadan()
    zadanie = Zadanie("Задання 1", "нове")
    wynik = lista.dodaj_zadanie(zadanie)
    assert len(lista.lista_zadan) == 1
    assert "dodane" in wynik

def test_dodaj_to_samo_zadanie_dwa_razy():
    lista = ListaZadan()
    zadanie = Zadanie("Задання 1", "нове")
    lista.dodaj_zadanie(zadanie)
    wynik = lista.dodaj_zadanie(zadanie)
    assert len(lista.lista_zadan) == 1
    assert "już" in wynik

# ListaZadan.usun_zadanie()

def test_usun_zadanie():
    lista = ListaZadan()
    zadanie = Zadanie("Задання 1", "нове")
    lista.dodaj_zadanie(zadanie)
    wynik = lista.usun_zadanie(0)
    assert len(lista.lista_zadan) == 0
    assert "usunięte" in wynik

def test_usun_zadanie_zly_indeks():
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Задання 1", "нове"))
    wynik = lista.usun_zadanie(99)
    assert len(lista.lista_zadan) == 1
    assert "Nie ma" in wynik

# ListaZadan.wyswietl_liste_zadan()

def test_wyswietl_pusta_lista(capsys):
    lista = ListaZadan()
    lista.wyswietl_liste_zadan()
    assert "pusta" in capsys.readouterr().out

def test_wyswietl_z_zadaniami(capsys):
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Задання 1", "нове"))
    lista.wyswietl_liste_zadan()
    assert "Задання 1" in capsys.readouterr().out
