---
title: Overview
description: The core loop and where each stage's data lives.
---

The game is **gem cutting and shopkeeping**: buy rough stone, chip off the skin, facet, sell.

This page only describes the flow; all numbers live on the data pages.

## Core loop

```
Buy rough ore (gamble) → Chip the stone skin → Facet → Sell → Buy more expensive ore
```

Data page for each stage:

| Stage | Page |
| --- | --- |
| License tiers, gamble ore, stone skin and glass | [Ore sources](../ores/) |
| Cut gains, scoring formula, utilization matrix | [Faceting](../faceting/) |
| 156 minerals: attributes, sources, temperatures | [Mineral index](../minerals/) |
| Anomalies, attachments and excrescences on ore | [Ore anomalies](../anomalies/) |
| Hunter clues and catalogue prices | [Mineral hunter](../hunts/) |
| 23 relics with bonuses and attributes | [Relics](../relics/) |

## Facts by stage

### Rough ore

Almost every rough stone is wrapped in stone skin; only chipping reveals the inside. Sources are split into nine license tiers (Copper → Silver → Gold → Quartz → Emerald → Sapphire → Ruby → Diamond → Master), and gamble ore only starts at **Gold**.

Channels: market merchants, licence-gated merchants, auction houses (inner field / outer field / auction / invite-only), and mineral hunter orders. See [Ore sources](../ores/) for tiers, source types and states.

### Stone skin

Judging the interior relies on shining a flashlight and reading the transmitted colour. Glass chunks (7 kinds, waste class) can be wrapped inside, and their transmitted colour resembles some minerals.

The skin's hardness / toughness can be lowered by heating with a burner; see each mineral's [temperature changes](../minerals/).

### Faceting

Cut value depends on the score multiplier, with **70** as the baseline. Impurity above 5% or corruption above 10% blocks cutting.

16 cuts are covered, each with a gain value and unlock stage. Full formulas and the utilization matrix are on [Faceting](../faceting/).

### Selling

Finished goods sell for money and reputation. Reputation and licence determine which source tiers you can reach.
