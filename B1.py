
filename = 'file.txt'

try:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    if content:
        print('Nội dung hiện tại của file:')
        print(content)
    else:
        print('File trống.')
except FileNotFoundError:
    print('File không tồn tại, sẽ tạo file mới khi ghi.')

new_line = input('Nhập dòng văn bản mới: ')

with open(filename, 'a', encoding='utf-8') as f:
    if not new_line.endswith('\n'):
        f.write(new_line + '\n')
    else:
        f.write(new_line)

print('Đã ghi dòng mới vào', filename)
