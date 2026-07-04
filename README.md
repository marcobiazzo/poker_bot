# poker_bot

Poker bot basato su [OpenSpiel](https://github.com/deepmind/open_spiel), la libreria di DeepMind per la ricerca su giochi e algoritmi di reinforcement learning/game theory (CFR, MCCFR, ecc.).

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Giochi poker disponibili in OpenSpiel

- `kuhn_poker` - versione semplificata a 3 carte, utile per prototipare algoritmi
- `leduc_poker` - versione intermedia, più vicina al vero poker
- `universal_poker` - motore configurabile stile ACPC (supporta varianti fino a Texas Hold'em)

## Struttura

```
poker_bot/
├── src/            # codice del bot
├── venv/           # virtualenv (non versionato)
├── requirements.txt
└── README.md
```
