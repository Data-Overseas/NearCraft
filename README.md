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
