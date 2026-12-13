---
title: Changelog
description: The game version the data matches, how game updates affect the data, and structural changes to the site.
---

## Data version

| Item | Value |
| --- | --- |
| Game version | 1.0.5 |
| Steam buildid | 27309189 |
| Last calibrated | 2026-12-13 |

The data comes from three sources: a friend's *Release Gem Quick Reference* spreadsheet, decompiled results from a community lookup tool, and unpacking the game itself (localization text and assets). Faceting cuts and faceting-table upgrades were parsed directly from game assets.

The site only records prices at **Standard** difficulty. The game has three difficulties — Comfortable / Standard / Tight — which differ in item purchase cost, rough-ore purchase cost, association fees and starting funds. Values need converting if you switch difficulty.

## How game updates affect the data

Only updates that change numbers or overturn existing conclusions are listed. Events and announcements alone are not.

### 1.0.5

- The site's data follows this version. The full mineral table, faceting formulas, hunter clues and relic bonuses were checked item by item.
- Faceting cuts expanded from the 16 previously listed to **42** (parsed directly from the game's `FacetMethod` items), with the face count added for each.
- Added "Gem Faceting Table" upgrade data: 7 batches of expanded cuts, 3 levels of memory, 4 levels of scrap recovery — with licence requirements, millennium coin cost, time and materials.
- The utilization matrix, the best cut per voxel tier, and ore shapes are not published for now.

## Site changes

Page additions and removals, structural changes and data corrections are recorded. Style and layout tweaks are not.

### 2026-12-13

- Site goes live: <https://reonnory.github.io/abyssal-wiki/>
- "Mechanics Overview" became "Lapidary's Lore", reproducing the in-game codex's "Mineral properties" and "Miscellanea" sections, each on its own page (`/lapidary/mineral`, `/lapidary/other`); the old `/start-here` is gone
- Minerals split into 11 category pages (`/minerals/<slug>`), with the `/minerals` overview kept
- Ore anomalies corrected to 7 per the codex, adding the previously missing "Eye" and "Heart"
- New "Commission" column in the mineral table, kept separate from "Sources"
- The old name "Jade & Pigment Merchant" in sources unified to the official in-game name "Jademonger"
