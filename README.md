# ØKOKRIM case

Løsningsforslag til et case for jobbintervju hos ØKOKRIM. Løsningen
dekker generering av testdata for bedragerianmeldelser og grafanalyse for å
finne sammenhenger mellom kontoer. Selve presentasjonen finnes i [løsning.ipynb](løsning.ipynb).

## Oppsett

Prosjektet bruker [uv](https://docs.astral.sh/uv/) og
Python >=3.13.

Oppsett med uv:

```bash
# Installer avhengigheter
uv sync

# Start Jupyter og åpne løsning.ipynb
uv run jupyter lab
```

eller uten uv:

```bash
# Opprett og aktiver et virtuelt miljø
python3 -m venv .venv
source .venv/bin/activate

# Installer avhengigheter
pip install -e .

# Start Jupyter og åpne løsning.ipynb
jupyter lab
```