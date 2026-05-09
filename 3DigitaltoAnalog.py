import numpy as np
import matplotlib.pyplot as plt

data = input("Enter binary data: ")

if not all(bit in "01" for bit in data):
    print("Invalid input! Use only 0 and 1.")
    exit()

bit_duration = 1
samples_per_bit = 100

t_bit = np.linspace(0, bit_duration, samples_per_bit)

def draw(signal, title):
    total_time = len(data) * bit_duration
    t = np.linspace(0, total_time, len(signal))

    plt.figure(figsize=(10, 3))
    plt.plot(t, signal)
    plt.title(title)
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.grid()
    plt.show()

def ask(data):
    signal = []

    carrier_frequency = 5

    for bit in data:
        if bit == '1':
            amplitude = 1
        else:
            amplitude = 0.3

        wave = amplitude * np.sin(2 * np.pi * carrier_frequency * t_bit)
        signal.extend(wave)

    return signal

def fsk(data):
    signal = []

    for bit in data:
        if bit == '1':
            frequency = 8
        else:
            frequency = 3

        wave = np.sin(2 * np.pi * frequency * t_bit)
        signal.extend(wave)

    return signal

def psk(data):
    signal = []

    carrier_frequency = 5

    for bit in data:
        if bit == '1':
            phase = 0
        else:
            phase = np.pi

        wave = np.sin(2 * np.pi * carrier_frequency * t_bit + phase)
        signal.extend(wave)

    return signal

while True:
    print("\n===== Digital Data to Analog Signal Conversion =====")
    print("1. ASK")
    print("2. FSK")
    print("3. PSK")
    print("4. Show All")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        draw(ask(data), "ASK - Amplitude Shift Keying")

    elif choice == 2:
        draw(fsk(data), "FSK - Frequency Shift Keying")

    elif choice == 3:
        draw(psk(data), "PSK - Phase Shift Keying")

    elif choice == 4:
        draw(ask(data), "ASK - Amplitude Shift Keying")
        draw(fsk(data), "FSK - Frequency Shift Keying")
        draw(psk(data), "PSK - Phase Shift Keying")

    elif choice == 5:
        print("Program ended.")
        break

    else:
        print("Invalid choice!")