---
title: Visão geral
description: O ciclo principal e onde ficam os dados de cada etapa.
---

O jogo é **lapidação de gemas e gestão de loja**: comprar bruto, remover a casca, lapidar, vender.

Esta página descreve só o fluxo; os números estão nas páginas de dados.

## Ciclo principal

```
Comprar minério (aposta) → Remover a casca → Lapidar → Vender → Comprar mais caro
```

Página de dados por etapa:

| Etapa | Página |
| --- | --- |
| Níveis de licença, minério de aposta, casca e vidro | [Minério de aposta](../ores/) |
| Ganhos de corte, fórmula de pontuação, matriz | [Lapidação](../faceting/) |
| 156 minerais: atributos, fontes, temperaturas | [Índice de minerais](../minerals/) |
| Anomalias, aderências e excrecências no minério | [Anomalias do minério](../anomalies/) |
| Pistas do caçador e preços do catálogo | [Caçador de minerais](../hunts/) |
| 23 relíquias com bônus e atributos | [Relíquias](../relics/) |

## Fatos por etapa

### Minério bruto

Quase toda pedra bruta vem coberta de casca; só ao abrir se vê o interior. As fontes se dividem em nove níveis de licença (Cobre → Prata → Ouro → Quartzo → Esmeralda → Safira → Rubi → Diamante → Mestre), e o minério de aposta só aparece a partir de **Ouro**.

Canais: comerciantes do mercado, comerciantes por licença, casas de leilão (campo interno / externo / leilão / convite) e encomendas ao caçador. Ver [Minério de aposta](../ores/).

### Casca de pedra

Para julgar o interior ilumina-se com a lanterna e lê-se a cor transmitida. Pode haver pedaços de vidro (7 tipos, refugo) cuja cor lembra alguns minerais.

Dureza / tenacidade da casca caem ao aquecer com o maçarico; valores nas [mudanças de temperatura](../minerals/).

### Lapidação

O valor após o corte depende do coeficiente de pontuação, base **70**. Acima de 5% de impureza ou 10% de corrupção não é possível lapidar.

São 16 cortes, cada um com ganho e nível de desbloqueio. Fórmulas e matriz em [Lapidação](../faceting/).

### Venda

As peças prontas rendem dinheiro e reputação. Reputação e licença determinam quais níveis de fonte são acessíveis.
