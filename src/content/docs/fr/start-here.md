---
title: Vue d’ensemble
description: La boucle principale et où se trouvent les données de chaque étape.
---

Le jeu est **taille de gemmes et gestion de boutique** : acheter du brut, retirer la peau de pierre, tailler, vendre.

Cette page ne décrit que le déroulé ; les chiffres sont sur les pages de données.

## Boucle principale

```
Acheter du minerai (pari) → Retirer la peau → Tailler → Vendre → Acheter plus cher
```

Page de données par étape :

| Étape | Page |
| --- | --- |
| Paliers de licence, minerai de pari, peau et verre | [Minerai de pari](../ores/) |
| Gains de taille, formule de score, matrice de rendement | [Taille](../faceting/) |
| 156 minéraux : attributs, sources, températures | [Index des minéraux](../minerals/) |
| Anomalies, attaches et excroissances sur le minerai | [Anomalies du minerai](../anomalies/) |
| Indices du chasseur et prix du catalogue | [Chasseur de minéraux](../hunts/) |
| 23 reliques avec bonus et attributs | [Reliques](../relics/) |

## Faits par étape

### Minerai brut

Presque toute pierre brute est couverte de peau de pierre ; seule l’ouverture révèle l’intérieur. Les sources se répartissent en neuf paliers de licence (Cuivre → Argent → Or → Quartz → Émeraude → Saphir → Rubis → Diamant → Maître), et le minerai de pari n’apparaît qu’à partir d’**Or**.

Canaux : marchands du marché, marchands soumis à licence, maisons de vente (champ intérieur / extérieur / vente / invitation) et commandes au chasseur. Voir [Minerai de pari](../ores/).

### Peau de pierre

Pour juger l’intérieur, on éclaire à la lampe et on lit la couleur transmise. Des morceaux de verre (7 sortes, rebut) peuvent être inclus, dont la couleur ressemble à certains minéraux.

Dureté / ténacité de la peau baissent en chauffant au brûleur ; valeurs dans les [changements de température](../minerals/).

### Taille

La valeur après taille dépend du coefficient de score, base **70**. Au-delà de 5 % d’impureté ou 10 % de corruption, la taille est impossible.

16 tailles sont recensées, chacune avec gain et palier de déblocage. Formules et matrice sur [Taille](../faceting/).

### Vente

Les pièces finies rapportent argent et réputation. Réputation et licence déterminent les paliers de sources accessibles.
