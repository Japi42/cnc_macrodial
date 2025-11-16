# cnc_macrodial

A USB CNC dial pendant, built around the Adafruit MacroPad.  Primarily supports the gSender CNC control software, with plans for limited support for Lightburn.

Designed to be simple to assemble without any soldering.  Most parts are available from Adafruit, with the enclosure 3D printed.

Currently functional:
- Key based jogging.
- Single-step jogging via the dial.
- Job control (start/pause/stop).
- Auto-sleep (OLED burn-in protection).

Being worked:
- High speed step-accurate jogging via the dial.
- Lightburn support
- Probing control

# Setup:
Follow the instructions for setting up the bootloader and Circuit Python here: https://learn.adafruit.com/adafruit-macropad-rp2040

Once you have the MacroPad booting into Circuit Python, drag and drop the contents of the cnc_macrodial folder to the MacroPad.  It should reboot and be ready to use.

# Usage:

Press the rotary encoder to switch to Selection mode, then rotate the encoder to switch between the different pages.  Press the encoder again to start the page.

Pages:
- Job Control (start/pause/stop)
- Arrow jog (jog using the keys)
- Dial jog (jog using the CNC rotary dial)
- Probe (control a tool probe)

The screen will display the title of the page, along with labels for the keys.  

If the pendant is not interacted with for 15 minutes it will go to sleep, with the screen and LEDs off.  Press the rotary encoder to awaken.

