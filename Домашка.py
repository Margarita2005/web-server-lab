import socket
from datetime import datetime

# Настройки сервера
HOST = 'localhost'
PORT = 8080

def parse_request(request):
    """Извлекает путь из первой строки HTTP-запроса."""
    lines = request.split('\r\n')
    if lines:
        # Пример: "GET /about HTTP/1.1" → разбиваем по пробелам
        parts = lines[0].split()
        if len(parts) >= 2:
            return parts[1]  # путь, например: '/', '/about'
    return None

def handle_request(path):
    """Формирует HTTP-ответ в зависимости от запрошенного пути."""
    if path == '/':
        body = '<h1>Hello, Web!</h1>'
        return (
            'HTTP/1.1 200 OK\r\n'
            'Content-Type: text/html; charset=utf-8\r\n'
            f'Content-Length: {len(body)}\r\n'
            '\r\n'
            + body
        )
    elif path == '/about':
        body = '<p>Это студент, изучающий сетевые технологии.</p>'
        return (
            'HTTP/1.1 200 OK\r\n'
            'Content-Type: text/html; charset=utf-8\r\n'
            f'Content-Length: {len(body)}\r\n'
            '\r\n'
            + body
        )
    elif path == '/google':
        # Перенаправление на Google
        return (
            'HTTP/1.1 302 Found\r\n'
            'Location: https://google.com\r\n'
            '\r\n'
        )
    else:
        body = '<h1>404 Not Found</h1><p>Страница не существует.</p>'
        return (
            'HTTP/1.1 404 Not Found\r\n'
            'Content-Type: text/html; charset=utf-8\r\n'
            f'Content-Length: {len(body)}\r\n'
            '\r\n'
            + body
        )

def main():
    # Создаём TCP-сокет
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        print(f'Сервер запущен на http://{HOST}:{PORT}')

        while True:
            try:
                client_socket, addr = server_socket.accept()
                print(f'Подключение от {addr}')

                with client_socket:
                    # Получаем данные запроса
                    data = client_socket.recv(1024)
                    if not data:
                        continue

                    request = data.decode('utf-8')
                    print("Запрос:\n", request[:200])  # выводим начало запроса

                    # Извлекаем путь
                    path = parse_request(request)
                    if path is None:
                        response = 'HTTP/1.1 400 Bad Request\r\n\r\n'
                    else:
                        response = handle_request(path)

                    # Отправляем ответ
                    client_socket.sendall(response.encode('utf-8'))

            except Exception as e:
                print(f'Ошибка: {e}')

if __name__ == '__main__':
    main()