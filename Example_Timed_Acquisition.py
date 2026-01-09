from coredaq_py_api import CoreDAQ
import time

daq = CoreDAQ("/dev/tty.usbmodem2054396453331") # Set your CoreDAQ port here

print("Device:", daq.idn())

# Streaming capture
# Sampling rate
daq.set_freq(50_000) 


#Arm - No External Trigger
daq.acq_arm(100_000)

#Start Acquisition
daq.acq_start()

start=time.time()
time.sleep(2.5)

end = time.time()
print(f"Acquired 100_000 frames in {end-start:.2f} seconds")

# Bulk transfer raw data → Watt arrays
ch = daq.transfer_frames_W(100_000)

print("Ch1 first 5 samples (W):", ch[0][:5])
print("Ch2 first 5 samples (W):", ch[1][:5])
print("Ch3 first 5 samples (W):", ch[2][:5])
print("Ch4 first 5 samples (W):", ch[3][:5])


daq.close()  # Close the connection cleanly

