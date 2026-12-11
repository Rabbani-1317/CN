def crc_division(data, gen):
    data = list(data)
    g_len = len(gen)

    for i in range(len(data) - g_len + 1):
        if data[i] == '1':
            for j in range(g_len):
                if data[i + j] == gen[j]:
                    data[i + j] = '0'
                else:
                    data[i + j] = '1'

    return "".join(data[-(g_len - 1):])


gen = input("Enter generator polynomial: ")
msg = input("Enter binary message: ")

# Step 1: Append (gen length - 1) zeros
padded = msg + "0" * (len(gen) - 1)
print("Message with zeros:", padded)

# Step 2: Calculate checksum and attach to message
checksum = crc_division(padded, gen)
transmitted = msg + checksum
print("Checksum (remainder):", checksum)
print("Transmitted message:", transmitted)

# Step 3: Receiver side error checking
received = input("Enter received message: ")
rem = crc_division(received, gen)

if rem == "0" * (len(gen) - 1):
    print("Received message is Error-Free")
else:
    print("Received message contains Error")