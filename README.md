# katalog-kolekcji-domowej
*[WIP]* 

Projekt wykonany w ramach przedmiotu Zaawansowane Programowanie Obiektowe (Automatyka i Robotyka, sem. 3.)

Aplikacja pozwala na katalogowanie multimediów (filmów, książek, muzyki, gier) fizycznych i cyfrowych, zarządzanie statusem wypożyczeń i zapis listy mediów do pliku JSON.

*[WIP]* Lista dostępnych poleceń:
- EXIT : Wyłącza program
- LIST : Wypisuje wszystkie wpisy z katalogu
- ADD  : Dodaje nowy wpis
- DEL *title* : Usuwa wpis o podanej nazwie *title*
- CLEAR : Usuwa wszystkie wpisy z katalogu
- SAVE : Zapisuje katalog do pliku
- LOAD : Wczytuje katalog z pliku

### Budowanie i uruchamianie
Aplikację można uruchomić poprzez skrypt `main.py` lub zbudowanie do pliku wykonywalnego za pomocą biblioteki `pyinstaller` poleceniem:
```
pip install pyinstaller
pyinstaller --onefile --spec ./build --name "katalog" ./main.py
```

### Testy jednostkowe
Testy napisane przy pomocy biblioteki wbudowanej `unittest` można uruchomić z wiersza poleceń otworzonego w głównym katalogu projektu poleceniem:
```
python -m unittest discover -s .\test
```

### Wykorzystanie LLM
- Utworzenie skryptów test.yml, release.yml, sprawdzone i poprawione ręcznie (Gemini)
