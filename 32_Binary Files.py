# Writing binary data
data = b'\x00\x01\x02\x03\x04'
with open('binary.dat', 'wb') as f:
    f.write(data)

# Reading binary data
with open('binary.dat', 'rb') as f:
    content = f.read()
    print(f"Bytes: {list(content)}")
