# Automatyzacja zwrotów Allegro

Narzędzie CLI automatyzujące proces dokumentacji zwrotów na platformie **Allegro**. Program pobiera dane o zwrotach, przetwarza je przez system **Apilo** i **WFirma** i generuje odpowiednie dokumenty - wszystko z poziomu wiersza poleceń, bez ręcznego przeklikiwania paneli.

## Funkcje

- Pobieranie zgłoszeń zwrotów z Allegro
- Synchronizacja danych zamówień i klientów przez Apilo
- Automatyczne tworzenie faktur korygujących w wFirma
- Działanie w pełni z poziomu CLI

## Integracje

| System | Rola                                       |
|--------|--------------------------------------------|
| Allegro | Źródło zgłoszeń zwrotów                    |
| Apilo | Pośrednik / synchronizacja danych zamówień |
| wFirma | Źródło dokumentów                          |

## Wymagania

- Python 3.x *(dostosuj do swojego stacku)*
- Dostęp do API: Allegro, Apilo, wFirma
- Klucze API skonfigurowane w pliku środowiskowym

## Instalacja

```bash
git clone https://github.com/uzytkownik/nazwa-repo.git
cd nazwa-repo
pip install -r requirements.txt
```

## Konfiguracja

Utwórz plik `.env` i uzupełnij dane dostępowe:

```env
ALLEGRO_CLIENT_ID=...
ALLEGRO_CLIENT_SECRET=...
APILO_API_TOKEN=...
WFIRMA_API_KEY=...
.... (wszystko użyte w config.py)
```

## Użycie

```bash
python main.py
```

## Licencja

MIT *(lub inna wybrana przez Ciebie)*