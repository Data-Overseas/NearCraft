# Dataset Overview

> Análise de datasets públicos para treino do NearCraft.  
> Fonte: [Bifrost AI — Top Datasets for Maritime AI Perception](https://www.bifrost.ai/blog/top-datasets-maritime-ai-perception)

---

## Prioridade Alta — Base de treino

### SPSCD Maritime Dataset
- **Ano:** 2023 | **Score Bifrost:** 13/15
- **Tamanho:** 19.337 imagens de alta resolução, 27.849 instâncias anotadas
- **Anotações:** Bounding boxes normalizadas
- **Classes:** 12 tipos de embarcação (veleiros, ferry, passageiros, carga...)
- **Cobertura:** Ambientes portuários, clima e iluminação variados
- **Acesso:** Open-source
- **Por que usar:** Projetado especificamente para **monitoramento portuário** — o cenário mais próximo do Porto de Santos

### MASTR1325
- **Ano:** 2019 | **Score Bifrost:** 10/15
- **Tamanho:** 1.325 imagens de alta qualidade
- **Anotações:** Segmentação semântica (mar, céu, ambiente)
- **Modais:** RGB + GPS/IMU sincronizados
- **Cobertura:** Vigilância costeira, embarcações pequenas, boias
- **Acesso:** Open-source
- **Por que usar:** Foco em embarcações pequenas costeiras — ideal para regime de **curto alcance**

### MODD2
- **Ano:** 2018 | **Score Bifrost:** 10/15
- **Tamanho:** 28 sequências de vídeo, 11.675 frames estéreo (1278×958)
- **Anotações:** Bounding boxes (obstáculos grandes/pequenos), bordas de água em polígono
- **Modais:** RGB estéreo, IMU, GPS, bússola
- **Cobertura:** Clima variado, diferentes horários do dia
- **Acesso:** Open-source
- **Por que usar:** Detecção de obstáculos pequenos em vídeo — ótimo para **rastreamento**

---

## Prioridade Média — Complementares

### WaterScenes
- **Ano:** 2024 | **Score Bifrost:** 12/15
- **Tamanho:** 54.120 conjuntos RGB, 200.000+ objetos
- **Anotações:** Boxes 2D, pixel-level, point clouds 3D (radar)
- **Modais:** RGB, radar, GPS, IMU
- **Uso:** Robustez em **condições adversas** (chuva, neblina, noite)

### MassMIND
- **Ano:** 2023 | **Score Bifrost:** 9/15
- **Tamanho:** 2.916 imagens LWIR (infravermelha)
- **Anotações:** Segmentação semântica e de instâncias
- **Modais:** Thermal (Long Wave Infrared)
- **Classes:** 7 (céu, água, ponte, obstáculo...)
- **Uso:** Se o projeto usar **câmeras térmicas** (noite, neblina densa)

### Pohang Canal Dataset
- **Ano:** 2023 | **Score Bifrost:** 10/15
- **Tamanho:** 6 cenários em rota de 7,5 km
- **Modais:** LiDAR, radar, thermal, RGB estéreo, omnidirecional
- **Cobertura:** Canal/porto, dia e noite, clima variado
- **Uso:** Cenário de **águas restritas** — geometricamente parecido com o canal do Porto de Santos

### LARS
- **Ano:** 2023 | **Score Bifrost:** 13/15
- **Tamanho:** 4.000+ frames rotulados, 40.000+ frames totais
- **Anotações:** Segmentação panóptica (3 stuff + 8 thing classes)
- **Uso:** Monitoramento de tráfego marítimo, bom para **fundo semântico**

---

## Não priorizar

| Dataset | Motivo |
|---|---|
| **SMD (Singapore, 2017)** | Datado; usar apenas como baseline de benchmark |
| **KOLOMVERSE** | Acesso por solicitação, burocracia desnecessária |
| **VAIS** | Baixa qualidade; todos os alvos rotulados como "boat" sem distinção |

---

## Dataset Próprio — Porto de Santos

> **Necessário para fine-tuning.** As condições locais (luminosidade, tipos de embarcação, fundo visual) diferem o suficiente dos datasets públicos para impactar a acurácia.

Itens a coletar:
- [ ] Vídeos/imagens de câmeras fixas do cais
- [ ] Variações de horário (madrugada, amanhecer, meio-dia, entardecer)
- [ ] Condições climáticas variadas (garoa, névoa marinha, sol forte)
- [ ] Classes locais: lanchas de prático, rebocadores, balsas, jet skis

---

## Decisões sobre Classes — SMD

| Classe | Decisão | Motivo |
|---|---|---|
| `Other` | **Excluída** | Catch-all com anotações inconsistentes — só adiciona ruído |
| `Flying bird/plane` | **Mantida** | A longa distância ocupa os mesmos pixels que uma embarcação; excluir causa falsos positivos |
| `Buoy` | **Mantida** | Visualmente parecida com embarcação parada; tê-la como classe evita confusão |

Dataset final gerado com `--skip-empty --exclude-classes "Other"` → `datasets/SMD-YOLO/`

---

*Última atualização: 2026-05-30*  
*Relacionado: [[Home]] | [[Planning/Roadmap]]*
