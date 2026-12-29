---
title: Changelog
description: The game version the data matches, how game updates affect the data, and structural changes to the site.
---

## Data version

| Item | Value |
| --- | --- |
| Game version | 1.0.8 |
| Data | 1.0.7 |
| Steam buildid (1.0.7) | 27480323 |
| Last calibrated | 2026-12-25 |

The data comes from three sources: a friend's *Release Gem Quick Reference* spreadsheet, decompiled results from a community lookup tool, and unpacking the game itself (localization text and assets). Faceting cuts and faceting-table upgrades were parsed directly from game assets.

The site only records prices at **Standard** difficulty. The game has three difficulties — Comfortable / Standard / Tight — which differ in item purchase cost, rough-ore purchase cost, association fees and starting funds. Values need converting if you switch difficulty.

## How game updates affect the data

What do you mean the game data I hadn't finished got hot-updated while I was asleep?

### 1.0.8 · 2026-12-28

- According to the official notes, obtaining the relevant document now reveals what a stele does without having to read it. The update adds controller support, larger text and blank necklace and crown templates, and improves Steam Deck display.
- Fixes cover auction payouts, loan repayments, consumable use and missing ore after loading. Some translations changed. The notes mention no price or recipe changes.

### 1.0.7

- Localization text was re-extracted for 1.0.7 (7159 entries): some title translations, association-fee wording, and the auction-income effect name were updated.
- The mineral effect for auction income is now “Money earned from auction sales”.
- Other data impacts of 1.0.7 are pending verification.

### 1.0.6

- Localization and faceting-table data were updated for 1.0.6 (text, five mineral renames, cuts and upgrades).
- The faceting table adds a three-level "Concave Cutting" upgrade line: each level unlocks 4 cuts, 12 in total; the cut table grows from 42 to 54.
- The Chinese names of five minerals were revised.
- Other values (higher licence fees, some corruption tools, etc.) await checking before being added.

### 1.0.5

- The site's data follows this version. The full mineral table, faceting formulas, hunter clues and relic bonuses were checked item by item.
- Faceting cuts expanded from the 16 previously listed to **42**, with the face count added for each.
- Added "Gem Faceting Table" upgrade data: 7 batches of expanded cuts, 3 levels of memory, 4 levels of scrap recovery — with licence requirements, millennium coin cost, time and materials.
- The utilization matrix, the best cut per voxel tier, and ore shapes are not published for now.

## Site changes

Page additions and removals, structural changes and data corrections are recorded. Style and layout tweaks are not.

### 2026-12-30

- The Master Perfumer, Great Library Pigment Master and Anomaly Researcher now have stories on their profile pages about blending perfume, preserving colour and taking photographs.
- Stories are also available for the Book-selling Moneylender, Satin-White Lady, Collector, Case Bearer, Guild Assessor and Tea Merchant Kamala Sahni. Story sections are collapsed by default to avoid spoilers.
- The 15 ore merchants’ profiles now group 84 lines of dialogue by scene and include 73 new supply announcements. Identical announcements appear only once. Also added notes on the Archaeologist’s minerals, the Courier Rat Trainer’s manual and leg band, and how the Mystery Merchant’s Lenten Stone relates to the Master Perfumer’s necklace commission.

### 2026-12-29

- Added the standalone "Fathomholm Chronicle" page in all 10 languages: an interactive chronicle timeline with a scroll-synced calendar dial and full-text / outline view toggle. Volume I (*The Shop Reopens*) includes Days 1–6 (tentative), Days 7–9 (verified in-game), and undated opening encounters and tasks.
- Added a wooden desk calendar on the homepage bookshelf linking directly to the Chronicle, and arranged the mobile homepage into a two-tier bookshelf.
- The chronicle now has 42 entries, with vermilion stamps on all 13 stages of the Fourth City. Mason, Reinhold and the Grey-Clad Visitor now have story sections that are collapsed by default.

### 2026-12-27

- Track your mineral and relic collections. Tick the box beside a name or filter the list to see what you’re missing. Mineral pages show both category and overall progress. All 10 languages share your progress in this browser. Clearing site data resets it.

- All 156 minerals now appear in the same order as in the in-game codex within each of the 11 categories.

### 2026-12-25

- Added 14 seated portraits to the merchant list. Now 30 of 31 cards have portraits. Press and hold Mason’s portrait to see an alternate appearance, then release to switch back.
- All three stele pages now explain where to find the documents and which gem and cut activate each stele.
- Click a tool name to see upgrade effects, costs and materials for 17 tools.
- Added upgrade materials for steles and workstations, ore filters and the crusher unlock requirements. Faceting upgrades are now available in all 10 languages.
- Added quantities and licence tiers for 49 items sold by Mason and the tea merchant. Inferred tiers are marked. Corrected the effects of Blue Arc Soda and Ninety-Two-Day Tea.
- Added gem effect values and corrected the effects for turquoise, agate, jadeite and lapis lazuli.

### 2026-12-17

- Catalyst Stele page: the output ore value table is replaced by a "Catalyst Calculator" — enter each ore's original value and stele upgrades to see the estimated cost and possible results.
- New "Story & Texts" page: 15 books in 10 languages, collapsed by default (contains spoilers; click to reveal the text).
- New "Faceting Profit Calculator": compares the expected income from selling the same rough stone directly or after faceting, with 54 cuts and 10 languages. Estimate based on a community model; jewelry crafting is not included. Tool author: Gatito. Entry points: the abacus icon to the right of the search box in the top bar, and the floating card on the right of the Minerals and Faceting pages.
- Mineral descriptions completed for all 156 minerals (10 languages); archive numbers added for 18 merchants.
- Tools page launched with 18 upgradable tools; Relics page adds a "Sources" column.
- 1.0.6 data additions: Gold's Dream 90, Glutton 133, Hauyne's effect, and seven glass blocks marked "No polish effect".

### 2026-12-13

- Site goes live: <https://reonnory.github.io/abyssal-wiki/>
- "Mechanics Overview" became "Lapidary's Lore", reproducing the in-game codex's "Mineral properties" and "Miscellanea" sections, each on its own page (`/lapidary/mineral`, `/lapidary/other`); the old `/start-here` is gone
- Minerals split into 11 category pages (`/minerals/<slug>`), with the `/minerals` overview kept
- Ore anomalies corrected to 7 per the codex, adding the previously missing "Eye" and "Heart"
- New "Commission" column in the mineral table, kept separate from "Sources"
- The old name "Jade & Pigment Merchant" in sources unified to the official in-game name "Jademonger"
