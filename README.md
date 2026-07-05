# Generator serializacji i komunikacja TCP

Ten projekt pokazuje, jak użyć pliku JSON jako definicji struktur danych, wygenerować kod Python do serializacji i deserializacji danych za pomocą Jinja2 oraz wykorzystać te struktury w komunikacji TCP.

## Co zawiera

- `interface.json` – definicja struktur danych w formacie JSON
- `generator.py` – generator kodu Python z użyciem Jinja2
- `generated_models.py` – wygenerowane klasy do serializacji/deserializacji
- `tcp_server.py` – prosty serwer TCP odbierający dane
- `tcp_client.py` – klient TCP wysyłający dane do serwera
- `tests/test_generated_models.py` – testy sprawdzające działanie serializacji

## Wymagania

- Python 3.9+
- Biblioteka `jinja2`

Możesz zainstalować ją poleceniem:

```bash
pip install jinja2
```

## Uruchomienie

1. Wygeneruj kod:

```bash
python generator.py
```

2. Uruchom serwer:

```bash
python tcp_server.py
```

3. W nowym terminalu uruchom klienta:

```bash
python tcp_client.py
```

## Testy

Uruchom testy poleceniem:

```bash
python -m pytest -q
```
