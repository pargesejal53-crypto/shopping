import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# Step 1: Load an audio file (WAV format)
sample_rate, audio = wavfile.read("sample_audio.wav")

# If stereo, take one channel
if audio.ndim > 1:
    audio = audio[:, 0]

# Step 2: Time domain representation
time = np.arange(len(audio)) / sample_rate

plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(time, audio)
plt.title("Time Domain Signal")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")

# Step 3: Frequency domain using FFT
fft_result = np.fft.fft(audio)
freqs = np.fft.fftfreq(len(fft_result), 1/sample_rate)

plt.subplot(2, 1, 2)
plt.plot(freqs[:len(freqs)//2], np.abs(fft_result)[:len(freqs)//2])
plt.title("Frequency Domain Signal")
plt.xlabel("Frequency [Hz]")
plt.ylabel("Magnitude")

plt.tight_layout()
plt.show()
