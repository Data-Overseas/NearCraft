"""
Captura a tela do monitor primário em tempo real e exibe detecções
em uma janela posicionada no segundo monitor.

Uso:
    .venv/bin/python scripts/screen_infer.py

Controles (janela de detecção):
    Q       — sair
    S       — alternar SAHI (tiled inference)
    +/-     — aumentar/diminuir confiança mínima
    R       — resetar confiança para o padrão (0.3)
    P       — pausar / retomar
"""

import argparse
import time
from pathlib import Path

import cv2
import mss
import numpy as np
from ultralytics import YOLO

# Posições dos monitores (detectadas via xrandr)
MONITOR_CAPTURE = {"left": 0,    "top": 0, "width": 1920, "height": 1080}  # HDMI-1
MONITOR_2_X     = 1920           # eDP-1 começa nesta posição X

COLORS = [
    (56,  56,  255),  # Vessel/ship
    (151, 157, 255),  # Speed boat
    (31,  112, 255),  # Ferry
    (29,  178, 255),  # Boat
    (49,  210, 207),  # Sail boat
    (10,  249, 72),   # Kayak
    (23,  204, 146),  # Buoy
    (134, 219, 61),   # Flying bird/plane
    (52,  147, 26),   # Other
]


def draw(frame, result, conf_thresh, scale=1.0):
    for box in result.boxes:
        if float(box.conf[0]) < conf_thresh:
            continue
        x1, y1, x2, y2 = (v / scale for v in box.xyxy[0].tolist())
        x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
        cls   = int(box.cls[0])
        conf  = float(box.conf[0])
        color = COLORS[cls % len(COLORS)]
        label = f"{result.names[cls]} {conf:.2f}"
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 1)
        cv2.rectangle(frame, (x1, y1 - th - 6), (x1 + tw + 4, y1), color, -1)
        cv2.putText(frame, label, (x1 + 2, y1 - 4),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 1)
    return frame


def draw_sahi(frame, predictions, class_names, scale=1.0):
    for pred in predictions:
        x1 = int(pred.bbox.minx / scale)
        y1 = int(pred.bbox.miny / scale)
        x2 = int(pred.bbox.maxx / scale)
        y2 = int(pred.bbox.maxy / scale)
        cls   = pred.category.id
        conf  = pred.score.value
        color = COLORS[cls % len(COLORS)]
        label = f"{class_names.get(cls, cls)} {conf:.2f}"
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 1)
        cv2.rectangle(frame, (x1, y1 - th - 6), (x1 + tw + 4, y1), color, -1)
        cv2.putText(frame, label, (x1 + 2, y1 - 4),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 1)
    return frame


def overlay_hud(frame, fps, conf, sahi_on, paused):
    h, w = frame.shape[:2]
    mode  = "SAHI" if sahi_on else "Normal"
    color = (0, 200, 100) if sahi_on else (0, 180, 255)
    status = "PAUSADO" if paused else "AO VIVO"
    cv2.rectangle(frame, (0, 0), (340, 90), (0, 0, 0), -1)
    cv2.putText(frame, f"NearCraft  {status}", (10, 22),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 1)
    cv2.putText(frame, f"FPS: {fps:5.1f}   Modo: {mode}", (10, 48),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 1)
    cv2.putText(frame, f"Conf: {conf:.2f}  [+/-]  [S] modo  [Q] sair", (10, 72),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
    return frame


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model",     default="nearcraft_nc1.pt")
    parser.add_argument("--conf",      type=float, default=0.3)
    parser.add_argument("--infer-size",type=int,   default=640,
                        help="Redimensiona frame para inferência (mais rápido). 0 = sem resize")
    parser.add_argument("--sahi",      action="store_true")
    parser.add_argument("--tile-size", type=int,   default=640)
    parser.add_argument("--overlap",   type=float, default=0.2)
    args = parser.parse_args()

    model = YOLO(args.model)

    sahi_model = None
    if args.sahi:
        from sahi import AutoDetectionModel
        sahi_model = AutoDetectionModel.from_pretrained(
            model_type="ultralytics",
            model_path=args.model,
            confidence_threshold=args.conf,
            device="cuda:0",
        )

    win = "NearCraft — Detecções"
    cv2.namedWindow(win, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(win, 1280, 720)
    cv2.moveWindow(win, MONITOR_2_X + 320, 180)   # centraliza no monitor 2

    conf      = args.conf
    sahi_on   = args.sahi
    paused    = False
    fps       = 0.0
    last_frame = None

    print("Capturando monitor primário (HDMI-1).")
    print("Janela de detecção aberta no monitor 2 (eDP-1).")
    print("Controles: Q=sair  S=SAHI  +/-=confiança  P=pausar")

    with mss.MSS() as sct:
        while True:
            t0 = time.perf_counter()

            if not paused:
                # Captura tela
                screenshot = sct.grab(MONITOR_CAPTURE)
                frame = np.array(screenshot)
                frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
                display = frame.copy()

                # Redimensiona para inferência se necessário
                if args.infer_size > 0:
                    scale  = args.infer_size / max(frame.shape[:2])
                    infer_w = int(frame.shape[1] * scale)
                    infer_h = int(frame.shape[0] * scale)
                    infer_frame = cv2.resize(frame, (infer_w, infer_h))
                else:
                    infer_frame = frame
                    scale = 1.0

                if sahi_on:
                    from sahi.predict import get_sliced_prediction
                    if sahi_model is None:
                        from sahi import AutoDetectionModel
                        sahi_model = AutoDetectionModel.from_pretrained(
                            model_type="ultralytics",
                            model_path=args.model,
                            confidence_threshold=conf,
                            device="cuda:0",
                        )
                    result = get_sliced_prediction(
                        infer_frame, sahi_model,
                        slice_height=args.tile_size,
                        slice_width=args.tile_size,
                        overlap_height_ratio=args.overlap,
                        overlap_width_ratio=args.overlap,
                        verbose=0,
                    )
                    display = draw_sahi(display, result.object_prediction_list, model.names, scale)

                else:
                    results = model.predict(infer_frame, conf=conf,
                                            device=0, verbose=False)
                    display = draw(display, results[0], conf, scale)

                last_frame = display
                fps = 1.0 / max(time.perf_counter() - t0, 1e-6)

            frame_show = last_frame.copy() if last_frame is not None else np.zeros((1080, 1920, 3), dtype=np.uint8)
            frame_show = overlay_hud(frame_show, fps, conf, sahi_on, paused)
            cv2.imshow(win, frame_show)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            elif key == ord("s"):
                sahi_on = not sahi_on
                print(f"Modo: {'SAHI' if sahi_on else 'Normal'}")
            elif key == ord("+") or key == ord("="):
                conf = min(conf + 0.05, 0.95)
                print(f"Confiança: {conf:.2f}")
            elif key == ord("-"):
                conf = max(conf - 0.05, 0.05)
                print(f"Confiança: {conf:.2f}")
            elif key == ord("r"):
                conf = 0.3
                print("Confiança resetada para 0.30")
            elif key == ord("p"):
                paused = not paused
                print("Pausado" if paused else "Retomado")

    cv2.destroyAllWindows()
    print("Encerrado.")


if __name__ == "__main__":
    main()
