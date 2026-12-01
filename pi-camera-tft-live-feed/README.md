# Raspberry Pi Camera Live Feed on TFT Display

Real-time video from a Raspberry Pi Camera Module streamed to an SPI TFT screen, written in Python with Picamera2.

![Live demo](images/demo.gif)

## Features
- Live camera preview on a 2.8" SPI TFT display
- Frames captured at display resolution (320x240) for a fast capture-to-screen loop
- Built-in FPS counter in the terminal
- Easy to extend with OpenCV (filters, face/object detection, overlays)

## Hardware
| Component | Details |
|---|---|
| Board | Raspberry Pi 4 |
| Camera | Raspberry Pi Camera Module (CSI ribbon), mounted on a stand |
| Display | 2.8" SPI TFT, ILI9341 driver (320x240) |
| Extras | Breadboard, jumper wires, 5V 3A power supply |

<p>
  <img src="images/hardware-setup.jpg" width="320" alt="Hardware setup">
  <img src="images/live-feed.jpg" width="320" alt="Live feed on the TFT">
</p>

## Wiring (TFT to Raspberry Pi)
| TFT Pin | Pi Pin |
|---|---|
| VCC | 3.3V |
| GND | GND |
| CS | GPIO8 (CE0) |
| RESET | GPIO25 |
| DC/RS | GPIO24 |
| SDI (MOSI) | GPIO10 |
| SCK | GPIO11 |
| LED (backlight) | 3.3V |

> Adjust the table if your wiring differs, and update `CS_PIN`, `DC_PIN`, `RESET_PIN` in `main.py` to match.

## Software
- Raspberry Pi OS (Bookworm)
- Python 3
- Picamera2, Pillow, `adafruit-circuitpython-rgb-display`

## Setup
```bash
# 1. Enable SPI and the camera
sudo raspi-config        # Interface Options -> SPI -> Enable

# 2. Install dependencies
sudo apt update
sudo apt install -y python3-picamera2 python3-pip python3-venv
git clone https://github.com/YOUR-USERNAME/pi-camera-tft-live-feed.git
cd pi-camera-tft-live-feed
python3 -m venv --system-site-packages venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Run
python3 main.py
```
Press `Ctrl+C` to stop.

## How It Works
1. Picamera2 captures frames from the Pi Camera at the TFT resolution.
2. The frame is converted to RGB and wrapped as a Pillow image.
3. The image is pushed to the ILI9341 display over SPI in a continuous loop.

## Configuration
Edit the top of `main.py`:

| Setting | Purpose |
|---|---|
| `ROTATION` | Screen orientation (0, 90, 180, 270) |
| `SWAP_RB` | Set to `True` if red and blue colors look swapped |
| `SPI_BAUDRATE` | Lower it (e.g. 24 MHz) if the display shows noise |
| `CS_PIN`, `DC_PIN`, `RESET_PIN` | GPIO pin assignments |

## Results
- Resolution: 320x240
- Frame rate: ~X FPS (replace with the number printed in your terminal)

## Troubleshooting
- **Blank screen:** confirm SPI is enabled and check the DC, RESET, and CS wires.
- **Blue or wrong colors:** toggle `SWAP_RB` in `main.py`.
- **Low FPS:** raise `SPI_BAUDRATE` or reduce the capture size.
- **Camera not detected:** reseat the ribbon cable and run `rpicam-hello`.

## Future Improvements
- Face/object detection overlay with OpenCV
- Wi-Fi streaming to a browser
- Touch controls and a snapshot button

## Author
**Yusuff Abdulazeez**
[LinkedIn](https://linkedin.com/in/yusuff-abdulazeez) | abdulazeezyusuf299@gmail.com

## License
MIT
