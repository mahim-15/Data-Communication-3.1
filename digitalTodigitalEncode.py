import matplotlib.pyplot as plt

data = input("Enter binary data: ")

def draw(signal, title):
    t = list(range(len(signal) + 1))
    y = signal + [signal[-1]]

    plt.figure(figsize=(10, 3))
    plt.step(t, y, where='post', label=title)
    plt.ylim(-2, 2)
    plt.yticks([-1, 0, 1])
    plt.xlabel("Time")
    plt.ylabel("Voltage")
    plt.title(title)
    plt.grid()
    plt.legend()
    plt.show()

while True:
    print("\n1. Unipolar NRZ")
    print("2. Polar NRZ-L")
    print("3. Polar NRZ-I")
    print("4. Manchester")
    print("5. Differential Manchester")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        signal = []
        for bit in data:
            if bit == '1':
                signal.append(1)
            else:
                signal.append(0)

        print("Signal:", signal)
        draw(signal, "Unipolar NRZ")

    elif choice == 2:
        signal = []
        for bit in data:
            if bit == '1':
                signal.append(1)
            else:
                signal.append(-1)

        print("Signal:", signal)
        draw(signal, "Polar NRZ-L")

    elif choice == 3:
        signal = []
        level = -1

        for bit in data:
            if bit == '1':
                level = -level
            signal.append(level)

        print("Signal:", signal)
        draw(signal, "Polar NRZ-I")

    elif choice == 4:
        signal = []
        for bit in data:
            if bit == '1':
                signal.append(-1)
                signal.append(1)
            else:
                signal.append(1)
                signal.append(-1)

        print("Signal:", signal)
        draw(signal, "Manchester")

    elif choice == 5:
        signal = []
        level = 1

        for bit in data:
            if bit == '0':
                level = -level

            signal.append(level)

            level = -level
            signal.append(level)

        print("Signal:", signal)
        draw(signal, "Differential Manchester")

    elif choice == 6:
        print("Program ended.")
        break

    else:
        print("Invalid choice!")