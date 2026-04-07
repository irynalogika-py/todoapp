"""
pytest test_simple.py
треба завжди — саме pytest знаходить всі функції test_*,
запускає їх і виводить результат.
"""

import os
from todoapp_json import Zadanie, ListaZadan


# Zadanie.opis()
def test_opis():
    zadanie = Zadanie("Kupić chleb", "nowe")
    assert zadanie.opis() == 'Zadanie "Kupić chleb" jest nowe'


# Zadanie.zmien_status_zadania()
def test_zmien_status_na_inny():
    zadanie = Zadanie("Kupić chleb", "nowe")
    wynik = zadanie.zmien_status_zadania("wykonane")
    assert zadanie.status_zadania == "wykonane"
    assert "wykonane" in wynik


def test_zmien_status_na_ten_sam():
    zadanie = Zadanie("Kupić chleb", "nowe")
    wynik = zadanie.zmien_status_zadania("nowe")
    assert zadanie.status_zadania == "nowe"
    assert "taki sam" in wynik


# ListaZadan.dodaj_zadanie()
def test_dodaj_zadanie():
    lista = ListaZadan()
    zadanie = Zadanie("Zadzwonić do lekarza", "nowe")
    wynik = lista.dodaj_zadanie(zadanie)
    assert len(lista.lista_zadan) == 1
    assert "dodane" in wynik


def test_dodaj_to_samo_zadanie_dwa_razy():
    lista = ListaZadan()
    zadanie = Zadanie("Zadzwonić do lekarza", "nowe")
    lista.dodaj_zadanie(zadanie)
    wynik = lista.dodaj_zadanie(zadanie)
    assert len(lista.lista_zadan) == 1
    assert "już" in wynik


# ListaZadan.usun_zadanie()
def test_usun_zadanie():
    lista = ListaZadan()
    zadanie = Zadanie("Posprzątać mieszkanie", "w trakcie")
    lista.dodaj_zadanie(zadanie)
    wynik = lista.usun_zadanie(0)
    assert len(lista.lista_zadan) == 0
    assert "usunięte" in wynik


def test_usun_zadanie_zly_indeks():
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Posprzątać mieszkanie", "w trakcie"))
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
    lista.dodaj_zadanie(Zadanie("Napisać raport", "nowe"))
    lista.wyswietl_liste_zadan()
    assert "Napisać raport" in capsys.readouterr().out


# ListaZadan.zapisz_do_json() i wczytaj_z_json()
TEST_PLIK = "test_zadania.json"  # окремий файл щоб не чіпати реальні дані


def test_zapisz_do_json():
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Kupić mleko", "nowe"))
    wynik = lista.zapisz_do_json(TEST_PLIK)
    assert os.path.exists(TEST_PLIK)  # файл створився
    assert "Zapisano" in wynik
    os.remove(TEST_PLIK)  # прибираємо після тесту


def test_wczytaj_z_json():
    # Спочатку зберігаємо
    lista = ListaZadan()
    lista.dodaj_zadanie(Zadanie("Kupić mleko", "nowe"))
    lista.dodaj_zadanie(Zadanie("Napisać raport", "w trakcie"))
    lista.zapisz_do_json(TEST_PLIK)

    # Потім читаємо в новий список
    nowa_lista = ListaZadan()
    wynik = nowa_lista.wczytaj_z_json(TEST_PLIK)
    assert len(nowa_lista.lista_zadan) == 2
    assert nowa_lista.lista_zadan[0].nazwa_zadania == "Kupić mleko"
    assert nowa_lista.lista_zadan[1].status_zadania == "w trakcie"
    assert "Wczytano" in wynik
    os.remove(TEST_PLIK)


def test_wczytaj_z_nieistniejacego_pliku():
    lista = ListaZadan()
    wynik = lista.wczytaj_z_json("nie_istnieje.json")
    assert len(lista.lista_zadan) == 0  # список залишився порожнім
    assert "nie istnieje" in wynik
