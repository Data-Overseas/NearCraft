# Roadmap

> Planejamento das etapas do NearCraft — foco exclusivo em detecção de longa distância.

---

## Fase 1 — Fundação de Dados
- [x] Análise de datasets públicos disponíveis
- [ ] Download e organização dos datasets prioritários (SPSCD, MASTR1325, MODD2)
- [ ] Definir estrutura de pastas em `datasets/`
- [ ] Planejar coleta de dataset próprio com as câmeras do Porto de Santos

## Fase 2 — Pipeline de Tiled Inference
- [ ] Escolher arquitetura de detector para small objects (YOLOv8 / RT-DETR / SAHI)
- [ ] Implementar divisão de frame em tiles com overlap configurável
- [ ] NMS global para recompor detecções nas coordenadas originais
- [ ] Benchmarkar mAP em alvos pequenos (< 32×32 px)

## Fase 3 — Rastreamento
- [ ] Integrar tracker (ByteTrack ou DeepSORT)
- [ ] Validar persistência de IDs entre frames
- [ ] Gerenciar entrada/saída de câmeras fixas (tracks que saem do frame)

## Fase 4 — Fine-tuning Local
- [ ] Coletar e anotar frames das câmeras fixas do Porto de Santos
- [ ] Variações: dia, entardecer, madrugada, névoa marinha, garoa
- [ ] Fine-tune do modelo com dados locais
- [ ] Validação em campo

## Fase 5 — Output e Integração
- [ ] Sistema de alertas e logging
- [ ] Visualização em tempo real (overlay de tracks)
- [ ] Opcional: integração com PTZ ou cueing por radar

---

*Última atualização: 2026-05-30*  
*Relacionado: [[Home]] | [[Architecture/System Architecture]] | [[Datasets/Dataset Overview]]*
