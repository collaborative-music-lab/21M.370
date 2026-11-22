import usb_hid
import usb_midi
import microcontroller
import time
import settings, ABOUT
import storage

clock_speed = 80 #in MHz
microcontroller.cpu.frequency = clock_speed * 1000000

NEW_NAME = "ROBIN"   # 11 characters max
storage.remount("/", readonly=False)
m = storage.getmount("/")
if m.label != NEW_NAME:   # only write to flash if the name is different
    m.label = NEW_NAME
storage.remount("/", readonly=True)

time.sleep(0.1)

# On the S3, we usually have to disable HID to make room for MIDI
usb_hid.disable()
usb_midi.enable()

print("USB MIDI enabled, USB HID disabled")
print("Clock speed set to ", microcontroller.cpu.frequency/1000000, "MHz")

boot_mode = settings.read_slot(ABOUT.new_boot_setting)

if boot_mode:
    # Edit mode: everything on
    storage.enable_usb_drive()
    usb_cdc.enable(console=True, data=False)
    print("Booting with USB drive ENABLED for editing")
else:
    # Normal mode: MIDI on, mass storage off
    storage.disable_usb_drive()
    usb_cdc.enable(console=True, data=False)
    print("Booting with USB drive disabled")