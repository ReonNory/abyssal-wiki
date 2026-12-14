---
title: Registro de alterações
description: A versão do jogo a que os dados correspondem, como as atualizações do jogo afetam os dados, e as mudanças estruturais do site.
---

## Versão dos dados

| Item | Valor |
| --- | --- |
| Versão do jogo | 1.0.6 |
| Steam buildid | 27375866 |
| Última calibração | 2026-12-14 |

Os dados vêm de três fontes: uma planilha «Referência rápida de gemas (versão final)» preparada por um amigo, os resultados descompilados de uma ferramenta de consulta da comunidade, e a desempacotamento do próprio jogo (textos de localização e recursos). Os cortes de facetas e as melhorias da bancada de facetamento foram lidos diretamente dos recursos do jogo.

O site registra preços apenas na dificuldade **Padrão**. O jogo tem três dificuldades — Folgado / Padrão / Apertado — que diferem em compras de itens, compras de minério bruto, taxas da associação e capital inicial. Ao trocar de dificuldade, os valores precisam ser convertidos manualmente.

## Como as atualizações do jogo afetam os dados

Só são registradas atualizações que mudam números ou derrubam conclusões anteriores. Eventos e anúncios isolados não entram.

### 1.0.6

- A localização e os dados da mesa de facetamento foram atualizados para a 1.0.6 (textos, cinco minerais renomeados, cortes e melhorias).
- A mesa de facetamento ganhou uma linha de melhoria "Corte Côncavo" em três níveis: 4 cortes por nível, 12 no total; a tabela de cortes passa de 42 para 54.
- Cinco minerais receberam novos nomes em chinês.
- Outras mudanças de valores e novos itens (efeito e valor de alguns minerais, anuidades mais altas, custos de ferramentas de corrupção, rebolo côncavo, engastes, novos projetos etc.) serão adicionados após verificação.

### 1.0.5

- Os dados do site seguem esta versão. A tabela completa de minerais, as fórmulas de facetamento, as pistas do caçador e os bônus de relíquias foram conferidos item por item.
- Os cortes de facetas passam dos 16 anteriores para **42** (lidos diretamente dos itens `FacetMethod` do jogo), com o número de facetas adicionado para cada um.
- Novos dados de melhoria da «Bancada de Facetamento de Gemas»: 7 níveis de cortes adicionais, 3 níveis de memória e 4 níveis de recuperação de sobras — com licença exigida, custo em moedas do milênio, tempo e materiais.
- A matriz de utilização, o melhor corte por nível de voxel e as formas de minério não são publicados por enquanto.

## Mudanças no site

São registradas inclusões e remoções de páginas, mudanças estruturais e correções de dados. Ajustes de estilo e layout não entram.

### 2026-12-13

- Site no ar: <https://reonnory.github.io/abyssal-wiki/>
- «Visão geral das mecânicas» vira «Saber do Lapidário», reproduzindo as duas seções do códice «Propriedades dos minerais» e «Outros conhecimentos», cada uma em sua própria página (`/lapidary/mineral`, `/lapidary/other`); o endereço antigo `/start-here` não existe mais
- Os minerais foram divididos em 11 páginas de categoria (`/minerals/<slug>`); a visão geral `/minerals` foi mantida
- As anomalias do minério foram corrigidas para 7 conforme o códice, com a adição de «Olho» e «Coração», que faltavam
- Nova coluna «Encomenda» na tabela de minerais, separada das «Fontes de obtenção»
- O antigo nome «Mercador de jade e pigmentos» foi unificado para o nome oficial do jogo, «Mercador de jade»
