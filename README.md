# E-commerce Product Catalogue - Pytest Suites

## Run
pip install -r requirements.txt
pytest

## Coverage
>85% achieved. HTML report: `htmlcov/index.html`

## Performance - 20,000 Records
- Add 20k: ~0.5s
- Search: ~0.005s
- Total Value: ~0.01s
- Tested on Windows 11, Python 3.11

## Features
Add, Get, Remove, Search, Filter by Category/Price, Sort, Total Value, Update Stock

## Edge Cases Covered
Empty name, negative price/stock, duplicate ID, not found, invalid price range, zero price/stock, case-insensitive search

## Trade-offs
- In-memory dict for speed (O(1) lookup) vs DB for persistence
- Chose dict for 20k scale, can migrate to SQLite for >100k

## Security Check
Input validation on all fields, no eval(), no SQL, type checks prevent injection
