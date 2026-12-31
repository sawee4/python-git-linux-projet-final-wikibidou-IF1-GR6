# MarketPulse - Wikibidous (IF1 groupe 6)

Sur un an, Nvidia et JPMorgan ont-ils fait mieux que le S&P 500 ?

MarketPulse est une application Python et Dash qui compare deux actions à leur indice de référence.

Le dashboard affiche les performances, les écarts avec l'indice et un graphique base 100, sur 1, 3, 6 ou 12 mois.

## Instruments

| Rôle | Nom | Ticker Yahoo |
|---|---|---|
| Indice | S&P 500 | `^GSPC` |
| Instrument A | Nvidia | `NVDA` |
| Instrument B | JPMorgan Chase | `JPM` |

## Lancer le projet

Prérequis : Linux, Git et Python 3.12 ou plus récent (testé avec 3.12 et 3.14), avec le module `venv`.

```bash
git clone https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6.git
cd python-git-linux-projet-final-wikibidou-IF1-GR6
./scripts/run.sh
```

Le script crée l'environnement virtuel, installe les dépendances et lance l'application.
Ouvrir ensuite http://127.0.0.1:8050/. Pour arrêter : `Ctrl+C`.

## Lancer les tests

Après un premier lancement du projet :

```bash
source .venv/bin/activate
ruff check .
ruff format --check .
pytest -q
```

Les tests fonctionnent sans connexion à Yahoo Finance. La CI GitHub Actions lance les mêmes commandes sur chaque Pull Request.

## Données et limites

- Source : Yahoo Finance, via `yfinance`. Un an de prix quotidiens.
- Prix : clôture ajustée des splits, hors dividendes, comme l'indice `^GSPC`. La performance des actions, surtout JPMorgan, est donc un peu sous-estimée.
- Dates : seules les dates communes aux trois séries sont comparées.
- Yahoo Finance peut être indisponible ou modifier ses données.
- Ce projet est pédagogique et ne constitue pas un conseil en investissement.

## Documentation

- [Cahier des charges](docs/PROJECT_SCOPE.md)
- [Structure du projet et script de lancement](docs/ISSUE_2_PROJECT_STRUCTURE.md)

## Équipe

- Côme Leblois ([@sawee4](https://github.com/sawee4))
- Aurélien Juvin ([@aureljvn](https://github.com/aureljvn))
- Gabin Poyet Poullet ([@Gabinpp3108](https://github.com/Gabinpp3108))