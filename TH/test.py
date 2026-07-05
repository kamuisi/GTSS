with open('input.txt', 'w') as f:
    data = ' '.join(map(str, range(1, 1000001)))
    f.write(data)

print("Đã tạo xong file input.txt!")