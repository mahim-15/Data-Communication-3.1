import numpy as np
import matplotlib.pyplot as plt

A = float(input("Enter amplitude: "))
f = float(input("Enter signal frequency: "))
fs = int(input("Enter sampling frequency: "))
L = int(input("Enter quantization levels: "))

t = np.linspace(0, 1, 1000)
x = A * np.sin(2 * np.pi * f * t)

ts = np.arange(0, 1, 1 / fs)
xs = A * np.sin(2 * np.pi * f * ts)

# Quantization
d = np.round((xs + A) / (2 * A) * (L - 1))
xd = (d / (L - 1)) * 2 * A - A

# Encoding
bits = int(np.ceil(np.log2(L)))

print("\nSampled values:")
print(xs)

print("\nQuantization indices:")
print(d.astype(int))

print("\nEncoded binary values:")
for value in d.astype(int):
    print(format(value, f'0{bits}b'), end=" ")

plt.plot(t, x, label="Analog signal")
plt.stem(ts, xd, label="Sampled + Quantized", basefmt=" ")
plt.step(ts, xd, where='post', label="Reconstructed digital")

plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Analog to Digital Conversion")
plt.legend()
plt.grid()
plt.show()