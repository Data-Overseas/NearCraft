> **Arquivado em 02/12/2026.** O NearCraft faz parte do [Vanguard](https://github.com/Data-Overseas/Vanguard) (módulo *Embarcações*), que usa modelos mais novos. Aqui ficam o treino do primeiro modelo (nc1) e as notas de pesquisa de maio e junho de 2026.
>
> Os arquivos pesados estão na [release](../../releases):
>
> | Arquivo na release | Caminho original |
> |---|---|
> | `nearcraft_nc1.pt` | raiz |
> | `nearcraft_nc1-run1-best.pt` | `.archived/nearcraft_nc1.pt` e `models/results/results_nearcraft_run1/runs/nearcraft_yolov8m/weights/best.pt` (idênticos) |
> | `yolov8m.pt`, `yolo26n.pt` | `models/results/results_nearcraft_run1/` |
> | `output_nc1_MVI_1451_Haze.mp4`, `output_nc1_MVI_1469.mp4` | `.archived/` |
> | `jmse-11-00578.epub` | raiz |

# **NearCraft**
> Real-time computer-vision detection and tracking of small vessels approaching ships in the Port of Santos
> - `Author` Gabriel L. S. Silva
---

## Overview

**NearCraft** is a computer-vision system that detects, tracks and flags **small vessels** — boats, launches, jet skis and other low-profile craft — operating in close proximity to large ships in the **Port of Santos**.

It is designed to work with both **fixed port cameras** (quays, towers) and **long-range optical/thermal sensors**, filling the blind spot left by AIS and radar: small craft frequently do **not** transmit AIS and are hard to resolve on radar near large hulls, so a vision layer is what actually "sees" them.

NearCraft is built for two operating regimes that share one codebase but differ in their detection strategy:

- **Short range** — within the basin, alongside the berth, or along a perimeter. Targets occupy enough pixels for a standard detector.
- **Long range** — small targets only a handful of pixels wide, requiring tiled inference, high-resolution sensors and (optionally) PTZ/radar cueing.

## Datasets

Public maritime datasets useful for pretraining and benchmarking:

- **Singapore Maritime Dataset (SMD)** — onshore and onboard maritime video.
- **SeaShips** — ship categories in coastal scenes.
- **MODS / MODD** — maritime obstacle detection, strong on small near-surface objects.
- **ABOships** — annotated boats and ships across scales.

> A site-specific dataset captured at the Port of Santos is strongly recommended — local vessel distribution, lighting and background differ enough from public data to materially affect accuracy.

## Contributing

Contributions are welcome. Please open an issue to discuss substantial changes before submitting a pull request.

## License

Distributed under the MIT License. See `LICENSE` for details.

## Acknowledgments

Built for maritime safety and port-security monitoring in the Port of Santos.
