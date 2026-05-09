import numpy as np
import matplotlib.pyplot as plt

# User input
Am = float(input("Enter message signal amplitude: "))
fm = float(input("Enter message signal frequency: "))

Ac = float(input("Enter carrier signal amplitude: "))
fc = float(input("Enter carrier signal frequency: "))

t = np.linspace(0, 1, 1000)

# Message and carrier signal
message = Am * np.sin(2 * np.pi * fm * t)
carrier = Ac * np.sin(2 * np.pi * fc * t)

# Modulation constants
ka = 0.5
kf = 10
kp = 5

def draw(signal, title):
    plt.figure(figsize=(10, 3))
    plt.plot(t, signal)
    plt.title(title)
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.grid()
    plt.show()

def am_modulation():
    am = (Ac + ka * message) * np.sin(2 * np.pi * fc * t)
    return am

def fm_modulation():
    fm_signal = Ac * np.sin(2 * np.pi * fc * t + kf * np.cumsum(message) / len(message))
    return fm_signal

def pm_modulation():
    pm = Ac * np.sin(2 * np.pi * fc * t + kp * message)
    return pm

while True:
    print("\n===== Analog to Analog Signal Conversion =====")
    print("1. Show Message Signal")
    print("2. Show Carrier Signal")
    print("3. AM - Amplitude Modulation")
    print("4. FM - Frequency Modulation")
    print("5. PM - Phase Modulation")
    print("6. Show All")
    print("7. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        draw(message, "Message Signal")

    elif choice == 2:
        draw(carrier, "Carrier Signal")

    elif choice == 3:
        draw(am_modulation(), "AM - Amplitude Modulation")

    elif choice == 4:
        draw(fm_modulation(), "FM - Frequency Modulation")

    elif choice == 5:
        draw(pm_modulation(), "PM - Phase Modulation")

    elif choice == 6:
        draw(message, "Message Signal")
        draw(carrier, "Carrier Signal")
        draw(am_modulation(), "AM - Amplitude Modulation")
        draw(fm_modulation(), "FM - Frequency Modulation")
        draw(pm_modulation(), "PM - Phase Modulation")

    elif choice == 7:
        print("Program ended.")
        break

    else:
        print("Invalid choice!")