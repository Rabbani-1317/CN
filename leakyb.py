cap = int(input("Enter bucket size: "))
rate = int(input("Enter output rate: "))
n = int(input("Enter number of seconds: "))

bucket = 0

for sec in range(1, n + 1):
    incoming = int(input("Enter incoming packets: "))
    bucket = bucket + incoming

    if bucket > cap:
        drop = bucket - cap
        bucket = cap
    else:
        drop = 0

    sent = min(bucket, rate)
    bucket = bucket - sent

    print("Sec:", sec, "Sent:", sent, "Left:", bucket, "Dropped:", drop)

sec = n + 1
while bucket > 0:
    sent = min(bucket, rate)
    bucket = bucket - sent
    print("Sec:", sec, "Sent:", sent, "Left:", bucket, "Dropped: 0")
    sec = sec + 1