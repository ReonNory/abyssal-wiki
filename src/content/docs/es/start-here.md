---
title: Resumen del sistema
description: El bucle principal y dónde están los datos de cada etapa.
---

El juego es **tallado de gemas y gestión de tienda**: comprar bruto, quitar la costra, facetar, vender.

Esta página solo describe el flujo; los números están en las páginas de datos.

## Bucle principal

```
Comprar mineral (apuesta) → Quitar la costra → Facetar → Vender → Comprar más caro
```

Página de datos por etapa:

| Etapa | Página |
| --- | --- |
| Niveles de licencia, mineral de apuesta, costra y vidrio | [Mineral de apuesta](../ores/) |
| Ganancias de corte, fórmula de puntuación, matriz | [Facetado](../faceting/) |
| 156 minerales: atributos, fuentes, temperaturas | [Índice de minerales](../minerals/) |
| Anomalías, adherencias y excrecencias en el mineral | [Anomalías del mineral](../anomalies/) |
| Pistas del cazador y precios del catálogo | [Cazador de minerales](../hunts/) |
| 23 reliquias con bonificaciones y atributos | [Reliquias](../relics/) |

## Datos por etapa

### Mineral bruto

Casi toda piedra bruta va cubierta de costra; solo al abrirla se ve el interior. Las fuentes se dividen en nueve niveles de licencia (Cobre → Plata → Oro → Cuarzo → Esmeralda → Zafiro → Rubí → Diamante → Maestro), y el mineral de apuesta solo aparece desde **Oro**.

Canales: mercaderes del mercado, mercaderes según licencia, casas de subastas (campo interior / exterior / subasta / invitación) y encargos al cazador. Ver [Mineral de apuesta](../ores/).

### Costra de piedra

Para juzgar el interior se ilumina con la linterna y se lee el color transmitido. Puede haber trozos de vidrio (7 tipos, desecho) cuyo color se parece al de algunos minerales.

La dureza / tenacidad de la costra baja al calentar con el quemador; valores en los [cambios de temperatura](../minerals/).

### Facetado

El valor tras el corte depende del coeficiente de puntuación, base **70**. Por encima de 5 % de impureza o 10 % de corrupción no se puede facetar.

Se recogen 16 cortes, cada uno con ganancia y nivel de desbloqueo. Fórmulas y matriz en [Facetado](../faceting/).

### Venta

Las piezas terminadas dan dinero y reputación. Reputación y licencia determinan a qué niveles de fuente se accede.
