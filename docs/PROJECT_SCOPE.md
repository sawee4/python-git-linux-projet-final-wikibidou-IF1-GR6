# MarketPulse : cahier des charges

## Équipe
- Équipe : Wikibidous, IF1 groupe 6
- Référent : Côme Leblois
- Membres et rôles :
  - Côme Leblois (@sawee4) : cadrage, CI, calculs financiers, version finale
  - Aurélien Juvin (@aureljvn) : données Yahoo, dashboard
  - Gabin Poyet Poullet (@gabinpp3108) : structure, alignement des dates, interactions
- Dépôt : https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6
- Date : 27/12/2026. Statut : en attente de validation par l'instructeur

## Question financière
Sur un an, Nvidia (technologie) et JPMorgan (banque) ont-ils fait mieux que le S&P 500 ?
Public visé : un investisseur qui compare deux secteurs au marché américain.

## Univers
| Rôle | Nom | Ticker Yahoo | Cotation | Lien avec l'indice |
|---|---|---|---|---|
| Indice | S&P 500 | ^GSPC | États-Unis | Référence |
| Instrument A | Nvidia | NVDA | NASDAQ | Membre du S&P 500 |
| Instrument B | JPMorgan Chase | JPM | NYSE | Membre du S&P 500 |

Justification : deux secteurs différents, même devise (USD), mêmes horaires de cotation.

## Données et hypothèses
- Source : Yahoo Finance via yfinance. Bloomberg : seulement si un accès est autorisé.
- Période : un an. Fréquence : quotidienne.
- Prix : clôture ajustée des splits, hors dividendes, car ^GSPC est aussi un indice hors dividendes.
- Limite : la performance des actions, surtout JPMorgan, est un peu sous-estimée.
- Dates : seules les dates communes aux trois séries sont gardées.
- Valeurs manquantes : la date est retirée et signalée, jamais inventée.
- Tests : données locales, toujours présentées comme un échantillon.

## Indicateurs
- Rendements quotidiens et performance cumulée (%)
- Base 100 : prix du jour / premier prix x 100
- Écart avec l'indice, pour A et pour B (points de pourcentage)

## Dashboard
- En-tête : indice, instruments, source, période, fréquence
- Trois indicateurs de performance et deux écarts avec l'indice
- Un graphique base 100 avec les trois courbes
- Interaction : choix de la période (1, 3, 6 ou 12 mois)
- Message clair si les données sont absentes ou incomplètes

## Backlog
Les critères d'acceptation sont détaillés dans chaque Issue.

| Issue | Sujet | Développeur | Reviewer |
|---|---|---|---|
| [#1](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/1) | Cahier des charges | Côme | Aurélien |
| [#2](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/2) | Structure et script de lancement | Gabin | Côme |
| [#3](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/3) | CI ruff et pytest | Côme | Gabin |
| [#4](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/4) | Données Yahoo Finance | Aurélien | Gabin |
| [#5](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/5) | Alignement des dates | Gabin | Aurélien |
| [#6](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/6) | Performances et base 100 | Côme | Aurélien |
| [#7](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/7) | Dashboard comparatif | Aurélien | Côme |
| [#8](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/8) | Choix de période et erreurs | Gabin | Côme |
| [#9](https://github.com/sawee4/python-git-linux-projet-final-wikibidou-IF1-GR6/issues/9) | Version finale | Côme | Gabin |

## Lancement et tests
- Lancer : ./scripts/run.sh
- Tester : ruff check . ; ruff format --check . ; pytest -q

## Risques et exclusions
- Risque : Yahoo Finance indisponible ou modifié
- Exclus : Docker, déploiement en ligne, prévisions, conseil en investissement