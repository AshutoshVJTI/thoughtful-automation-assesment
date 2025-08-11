## Package Sorter

Decides whether a package should be dispatched to the `STANDARD`, `SPECIAL`, or `REJECTED` stack based on dimensions and mass.

### Rules
- Bulky if volume (width × height × length) ≥ 1,000,000 cm³ or any dimension ≥ 150 cm
- Heavy if mass ≥ 20 kg
- Stacks:
  - `REJECTED`: bulky and heavy
  - `SPECIAL`: bulky or heavy (but not both)
  - `STANDARD`: neither bulky nor heavy

### Usage
```python
from sorter import sort

print(sort(100, 100, 100, 5))  # SPECIAL (bulky by volume)
```

### Run tests
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```


