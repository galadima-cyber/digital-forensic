import hashlib

device = r"\\.\PhysicalDrive1"
sha256 = hashlib.sha256()

with open(device, "rb") as usb:
    while True:
        data = usb.read(4 * 1024 * 1024)
        if not data:
            break
        sha256.update(data)

print("USB SHA-256:", sha256.hexdigest())