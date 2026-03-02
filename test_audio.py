import pyaudio

# Setup constants
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
CHUNK = 1024
RECORD_SECONDS = 3

audio = pyaudio.PyAudio()

# Start Recording
print("Recording...")
stream = audio.open(format=FORMAT, channels=CHANNELS,
                rate=RATE, input=True,
                frames_per_buffer=CHUNK)

frames = []
for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
    data = stream.read(CHUNK)
    frames.append(data)

print("Finished recording. Playing back...")

# Stop Recording
stream.stop_stream()
stream.close()

# Start Playback
stream = audio.open(format=FORMAT, channels=CHANNELS,
                rate=RATE, output=True,
                frames_per_buffer=CHUNK)

for data in frames:
    stream.write(data)

# Cleanup
stream.stop_stream()
stream.close()
audio.terminate()
print("Done!")