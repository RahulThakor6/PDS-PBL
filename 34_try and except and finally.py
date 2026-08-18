try:
    file = open('data.txt', 'r')
    content = file.read()
except FileNotFoundError:
    print("File not found, creating sample data")
    with open('data.txt', 'w') as f:
        f.write("Sample data")
finally:
    print("File operation attempted")
