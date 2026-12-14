---
title: Journal des modifications
description: La version du jeu à laquelle correspondent les données, l'effet des mises à jour du jeu sur les données, et les changements structurels du site.
---

## Version des données

| Élément | Valeur |
| --- | --- |
| Version du jeu | 1.0.6 |
| Steam buildid | 27375866 |
| Dernier calage | 2026-12-14 |

Les données proviennent de trois sources : un tableur « Référence rapide des gemmes (version finale) » préparé par un ami, les résultats décompilés d'un outil de consultation communautaire, et le dépaquetage du jeu lui-même (textes de localisation et ressources). Les tailles de facettes et les améliorations de l'établi de facettage ont été lues directement dans les ressources du jeu.

Le site n'enregistre que les prix en difficulté **Standard**. Le jeu propose trois difficultés — Confortable / Standard / Serré — qui diffèrent sur les achats d'objets, les achats de minerai brut, les cotisations et le capital de départ. En cas de changement, il faut convertir soi-même.

## Effet des mises à jour du jeu sur les données

Seules les mises à jour qui changent des chiffres ou renversent des conclusions sont notées. Les événements et annonces seuls ne le sont pas.

### 1.0.6

- La localisation et les données de la table de facettage ont été mises à jour pour la 1.0.6 (textes, cinq minerais renommés, tailles et améliorations).
- La table de facettage ajoute une ligne d'amélioration « Taille concave » en trois niveaux : 4 tailles par niveau, 12 au total ; le tableau passe de 42 à 54 tailles.
- Cinq minerais ont reçu de nouveaux noms chinois.
- Les autres changements de valeurs et nouveaux objets (effet et valeur de certains minerais, cotisations plus élevées, coûts des outils de corruption, meule concave, serti, nouveaux plans, etc.) seront ajoutés après vérification.

### 1.0.5

- Les données du site suivent cette version. Le tableau complet des minéraux, les formules de facettage, les indices du chasseur et les bonus de reliques ont été vérifiés point par point.
- Les tailles de facettes passent des 16 précédemment listées à **42** (lues directement dans les objets `FacetMethod` du jeu), avec le nombre de facettes ajouté pour chacune.
- Ajout des données d'amélioration de l'« Établi de facettage » : 7 paliers de tailles supplémentaires, 3 niveaux de mémoire, 4 niveaux de récupération de chutes — avec la licence requise, le coût en pièces millénaires, la durée et les matériaux.
- La matrice d'utilisation, la meilleure taille par palier de voxels et les formes de minerai ne sont pas publiées pour l'instant.

## Changements du site

Ajouts et suppressions de pages, changements structurels et corrections de données sont notés. Les ajustements de style et de mise en page ne le sont pas.

### 2026-12-13

- Mise en ligne : <https://reonnory.github.io/abyssal-wiki/>
- « Aperçu des mécaniques » devient « Savoir du lapidaire », reprenant les deux sections du codex « Propriétés des minéraux » et « Autres connaissances », chacune sur sa propre page (`/lapidary/mineral`, `/lapidary/other`) ; l'ancienne adresse `/start-here` n'existe plus
- Les minéraux sont répartis en 11 pages de catégorie (`/minerals/<slug>`), la vue d'ensemble `/minerals` est conservée
- Les anomalies du minerai sont corrigées à 7 selon le codex, avec ajout des « Œil » et « Cœur » manquants
- Nouvelle colonne « Commande » dans le tableau des minéraux, distincte des « Sources d'obtention »
- L'ancien nom « Marchand de jade et de pigments » dans les sources est unifié en « Marchand de jade », nom officiel du jeu
