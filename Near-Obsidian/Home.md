# NearCraft — Second Brain

> Detecção e rastreamento de embarcações em longa distância no Porto de Santos, usando câmeras fixas já instaladas em postes da infraestrutura do porto.

## Navegação

- [[Datasets/Dataset Overview]] — análise e seleção de datasets para treino
- [[Architecture/System Architecture]] — visão geral do sistema
- [[Planning/Roadmap]] — planejamento e etapas do projeto

## Contexto

**Cenário:** Câmeras fixas, elevadas, já instaladas em postes do Porto de Santos observam grandes extensões de água. As embarcações aparecem como alvos pequenos (poucos pixels) na imagem.

**Foco único: detecção de longa distância.**  
Não há pipeline de curto alcance. O objetivo não é detectar embarcações próximas a navios específicos — é detectar e rastrear qualquer embarcação visível pelas câmeras fixas, a distância.

**Desafios principais:**
- Alvos de poucos pixels — detectores convencionais não funcionam sem adaptação
- Fundo complexo: reflexos na água, infraestrutura portuária, esteiras de ondas, variação climática
- Câmeras fixas e elevadas — perspectiva e escala previsíveis por câmera

---
*Vault iniciado em 2026-05-30*
