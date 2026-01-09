from coredaq_py_api import CoreDAQ
import time

daq = CoreDAQ("/dev/tty.usbmodem2054396453331") # Set your CoreDAQ port here

print("Device:", daq.idn())

# Streaming capture
# Sampling rate
daq.set_freq(50_000)

# Snapshot (quick voltage read) with 5 frames averaging
print("Snapshot 5 frames (mV):", daq.snapshot_mV(5)) # Output in mV
print("Gains : ", daq.snapshot_mV(1)[1]) # Returns current gains
print("Snapshot 5 frames (Watts):", daq.snapshot_W(1)) # Output in Watts

daq.close() # Close the connection cleanly






