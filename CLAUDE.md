# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**NearCraft** is a computer-vision system for real-time detection and tracking of vessels at the **Port of Santos**, using **fixed cameras already installed on port poles/infrastructure**. The system operates exclusively in the **long-range regime**: cameras are stationary, elevated, and observe large stretches of water where vessels appear as small targets (few pixels wide).

The goal is not proximity detection relative to ships — it is general vessel detection and tracking from fixed ground infrastructure at distance.

## Detection Approach

- **Single regime: long-range only** — no short-range pipeline
- Targets are small (few pixels), requiring **tiled inference** over high-resolution frames
- Input source: fixed cameras on existing port poles (no onboard cameras)
- Optionally integrated with PTZ cueing or radar for directing attention

## Technical Constraints

- Must handle targets at low pixel resolution — standard detectors (trained on large objects) will underperform without adaptation
- Background is complex: water reflections, port infrastructure, wakes, weather variation
- Camera viewpoints are fixed and elevated — perspective and scale are predictable per camera

## Dataset Notes

The `datasets/` directory is the designated location for training/evaluation data. Prioritized public datasets:

- **SPSCD Maritime** — port environments, 12 vessel classes, 19k images (primary)
- **MASTR1325** — coastal small vessel surveillance, semantic segmentation
- **MODD2** — small obstacle detection in video sequences, varied weather
- **WaterScenes** — adverse condition robustness (rain, fog, night)
- **Pohang Canal** — multi-modal, restricted waterway similar to Santos canal

A site-specific dataset captured at the Port of Santos is required for fine-tuning — local vessel types, lighting, and background differ materially from public data.

## Development Environment

Always use the project `.venv` for scripts and Jupyter notebooks:

```bash
source .venv/bin/activate
# or run directly:
.venv/bin/python scripts/screen_infer.py
```

Installed packages: `scipy`, `numpy`, `opencv-python`, `tqdm`, `jupyter`, `ultralytics`, `sahi`, `albumentations`, `matplotlib`.

## Scripts

- [scripts/screen_infer.py](scripts/screen_infer.py) — captura o monitor primário em tempo real e exibe detecções em janela no segundo monitor. Controles: `Q` sair, `S` alternar SAHI, `+/-` confiança, `P` pausar. Usa `nearcraft_nc1.pt` por padrão.

## Notebooks

- [notebooks/01_eda.ipynb](notebooks/01_eda.ipynb) — análise exploratória dos datasets (distribuição de classes, tamanho de objetos, amostras anotadas).
- [ncvmodel-nearcraft.ipynb](ncvmodel-nearcraft.ipynb) — versão local do notebook de treino (referência).
- [kaggle-ipynb/nearcraft-train-nc.ipynb](kaggle-ipynb/nearcraft-train-nc.ipynb) — notebook de treino para upload no Kaggle (versão ativa).

## Modelos

- `nearcraft_nc1.pt` — YOLOv8m treinado no NearCraft-Full (SMD + SPSCD), 9 classes PT-BR.

## Status

Modelo v1 treinado e funcional para detecção em tempo real via `screen_infer.py`. Próximo passo: coletar dataset do Porto de Santos para fine-tuning.
