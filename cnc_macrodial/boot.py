# SPDX-FileCopyrightText: Copyright (c) 2021 Dan Halbert for Adafruit Industries
#
# SPDX-License-Identifier: Unlicense

import usb_hid
import usb_cdc

import adafruit_radial_controller.device

usb_cdc.enable(console=False, data=True)

REPORT_ID = 5

radial_controller_device = adafruit_radial_controller.device.device(REPORT_ID)
usb_hid.enable((usb_hid.Device.KEYBOARD,radial_controller_device))
#usb_hid.enable((usb_hid.Device.KEYBOARD))

