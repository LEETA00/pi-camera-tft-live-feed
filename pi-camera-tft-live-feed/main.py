#!/usr/bin/env python3
"""
Raspberry Pi Camera live feed on an SPI TFT display.

Default setup: ILI9341 (320x240) over SPI0, Picamera2, Pillow.
Using ST7789 instead? See the DISPLAY DRIVER section below.
"""

import time

import board
import digitalio
from adafruit_rgb_display import ili9341  # swap for st7789 if needed
from picamera2 import Picamera2
from PIL import Image

# ---------------- CONFIG ----------------
CS_PIN = board.CE0       # GPIO8
DC_PIN = board.D24       # GPIO24
RESET_PIN = board.D25    # GPIO25
SPI_BAUDRATE = 48_000_000
ROTATION = 90            # 0 / 90 / 180 / 270
SWAP_RB = False          # set True if red and blue look swapped
SHOW_FPS = True
# ----------------------------------------


def init_display():
    spi = board.SPI()

    # ---- DISPLAY DRIVER ----
    # ILI9341:
    disp = ili9341.ILI9341(
        spi,
        cs=digitalio.DigitalInOut(CS_PIN),
        dc=digitalio.DigitalInOut(DC_PIN),
        rst=digitalio.DigitalInOut(RESET_PIN),
        baudrate=SPI_BAUDRATE,
        rotation=ROTATION,
    )
    # ST7789 (uncomment and import st7789 above):
    # disp = st7789.ST7789(
    #     spi, cs=digitalio.DigitalInOut(CS_PIN),
    #     dc=digitalio.DigitalInOut(DC_PIN),
    #     rst=digitalio.DigitalInOut(RESET_PIN),
    #     baudrate=SPI_BAUDRATE, width=240, height=240, x_offset=0, y_offset=80,
    #     rotation=ROTATION,
    # )
    return disp


def init_camera(width, height):
    picam2 = Picamera2()
    config = picam2.create_preview_configuration(
        main={"size": (width, height), "format": "RGB888"}
    )
    picam2.configure(config)
    picam2.start()
    time.sleep(0.5)  # let auto exposure settle
    return picam2


def main():
    disp = init_display()
    width, height = disp.width, disp.height
    picam2 = init_camera(width, height)

    print(f"Streaming to {width}x{height} display. Ctrl+C to stop.")
    frames, t0 = 0, time.time()

    try:
        while True:
            frame = picam2.capture_array()  # numpy array, BGR byte order

            # "RGB888" in Picamera2 is stored B,G,R -> flip to get true RGB
            if not SWAP_RB:
                frame = frame[:, :, ::-1]

            disp.image(Image.fromarray(frame))

            frames += 1
            if SHOW_FPS and frames % 30 == 0:
                now = time.time()
                print(f"{30 / (now - t0):.1f} FPS")
                t0 = now
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        picam2.stop()


if __name__ == "__main__":
    main()
