data = input("Enter binary data: ")

if not all(bit == '0' or bit == '1' for bit in data):
    print("Invalid input! Enter only 0 and 1.")
else:
    count = data.count('1')

    # Sender side: generate parity bit
    if count % 2 == 0:
        parity_bit = '0'
    else:
        parity_bit = '1'

    codeword = data + parity_bit

    print("\nSender Side")
    print("Data:", data)
    print("Number of 1s:", count)
    print("Parity bit:", parity_bit)
    print("Codeword:", codeword)

    # Receiver side
    received = input("\nEnter received codeword: ")

    if not all(bit == '0' or bit == '1' for bit in received):
        print("Invalid received codeword!")
    else:
        received_count = received.count('1')

        print("\nReceiver Side")
        print("Received codeword:", received)
        print("Number of 1s:", received_count)

        if received_count % 2 == 0:
            print("Accepted by receiver: No error detected")
        else:
            print("Rejected by receiver: Error detected")