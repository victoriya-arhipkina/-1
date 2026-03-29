# Автор: Архипкина Виктория Михайловна, группа 1131

import socket


def send_request(path='/', user_agent='MyStudentBot/1.0'):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('127.0.0.1', 8000))

    request = (
        f'GET {path} HTTP/1.1\r\n'
        'Host: localhost\r\n'
        f'User-Agent: {user_agent}\r\n'
        'Connection: close\r\n\r\n'
    )

    sock.sendall(request.encode('utf-8'))

    parts = []
    while True:
        data = sock.recv(4096)
        if not data:
            break
        parts.append(data)

    sock.close()
    return b''.join(parts).decode('utf-8', errors='ignore')


if __name__ == '__main__':
    print('Успешный запрос:')
    print(send_request('/'))
    print('\n' + '=' * 50 + '\n')

    print('Запрос несуществующей страницы:')
    print(send_request('/unknown_page_test'))
