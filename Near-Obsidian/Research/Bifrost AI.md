# Bifrost AI

> Plataforma de geração de dados sintéticos para visão computacional marítima.  
> Site: https://www.bifrost.ai/maritime

---

## O que é

Bifrost **não é um sistema de detecção** — é uma plataforma que gera **imagens sintéticas anotadas** para treinar modelos. O usuário configura câmeras, tipos de embarcação e condições ambientais; a plataforma entrega um dataset com anotações pixel-perfect.

## Relevância para o NearCraft

| Capability | Relevância |
|---|---|
| Câmeras fixas em ambiente portuário | Alta — cenário idêntico ao NearCraft |
| Simulação de neblina, chuva, noite | Alta — condições do Porto de Santos |
| Assets: lanchas, rebocadores, ferries, cargueiros | Alta — classes necessárias |
| Anotações pixel-perfect (segmentação + bbox) | Alta — qualidade superior ao SMD |
| RGB + Thermal multi-sensor | Média — relevante se câmeras térmicas forem adicionadas |

## Por que é estratégico

O EDA revelou que os datasets públicos têm poucos objetos pequenos em perspectiva de câmera elevada de porto. A Bifrost resolve exatamente esse gap: seria possível gerar sinteticamente embarcações pequenas a 500m–2km, da perspectiva dos postes já instalados, em condições locais específicas.

## Limitações

- Plataforma comercial — sem preço público, acesso via "Book a Demo"
- Pode ser inviável financeiramente na fase inicial do projeto
- Dados sintéticos exigem validação em dados reais para garantir transferência de domínio

## Status

Referência estratégica para fase futura. Prioritário quando o dataset próprio do Porto de Santos for insuficiente para fine-tuning em condições adversas.

---

*Última atualização: 2026-05-30*  
*Relacionado: [[Datasets/Dataset Overview]] | [[Planning/Roadmap]]*
