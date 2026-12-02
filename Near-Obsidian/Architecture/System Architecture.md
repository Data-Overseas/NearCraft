# System Architecture

> Arquitetura do NearCraft — detecção de longa distância via câmeras fixas no Porto de Santos.

---

## Regime Único: Longa Distância

```
┌────────────────────────────────────────────────────────────────┐
│               Câmeras fixas nos postes do porto                │
│         (infraestrutura já instalada — posição elevada)        │
└───────────────────────────┬────────────────────────────────────┘
                            │ frames de alta resolução
                            ▼
┌────────────────────────────────────────────────────────────────┐
│                    Tiled Inference                              │
│  Frame dividido em tiles sobrepostos → detector roda em cada   │
│  tile → NMS global recompõe detecções em coordenadas originais │
└───────────────────────────┬────────────────────────────────────┘
                            │ bounding boxes
                            ▼
┌────────────────────────────────────────────────────────────────┐
│                       Rastreamento                             │
│           ByteTrack / DeepSORT — IDs persistentes             │
└───────────────────────────┬────────────────────────────────────┘
                            │ tracks
                            ▼
┌────────────────────────────────────────────────────────────────┐
│              Output — Alertas / Visualização / Log             │
└────────────────────────────────────────────────────────────────┘
```

## Restrições Técnicas

- **Alvos pequenos** — poucos pixels de largura. Detectores treinados em objetos grandes (COCO) sofrem sem adaptação (data augmentation de escala, loss focado em small objects)
- **Tiled inference obrigatório** — o frame completo de alta resolução é dividido em tiles menores com overlap para que o detector "veja" os alvos em escala adequada
- **Fundo complexo** — reflexos na água, infraestrutura, esteiras de ondas, variações climáticas e de iluminação ao longo do dia
- **Câmeras estacionárias** — perspectiva e escala são fixas por câmera, o que permite calibração estática e supressão de fundo aprendido

## Fontes de Entrada

- Câmeras RGB fixas nos postes do Porto de Santos
- Opcional: integração com PTZ ou radar para cueing direcional

## Pipeline (a definir)

- [ ] Ingestão de vídeo / frames (RTSP, arquivo)
- [ ] Pré-processamento (normalização, divisão em tiles com overlap)
- [ ] Detecção por tile (modelo a escolher — YOLO small-object, SAHI, etc.)
- [ ] NMS global + remapeamento para coordenadas originais
- [ ] Rastreamento (ByteTrack ou DeepSORT)
- [ ] Output (alertas, visualização, logging)

## Decisões em Aberto

- [ ] Arquitetura do detector: YOLOv8-small / RT-DETR / SlimSAHI
- [ ] Resolução de entrada por tile
- [ ] Política de overlap entre tiles
- [ ] Estratégia de supressão de fundo estático

---

*Última atualização: 2026-05-30*  
*Relacionado: [[Home]] | [[Datasets/Dataset Overview]] | [[Planning/Roadmap]]*
