# Автор: Архипкина Виктория Михайловна, группа 1131

from http.server import HTTPServer, BaseHTTPRequestHandler


class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            text = 'Привет! Это простой ответ от сервера.'
            data = text.encode('utf-8')

            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            text = 'Страница не найдена'
            data = text.encode('utf-8')

            self.send_response(404)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)


if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 8000), MyHandler)
    print('Сервер запущен: http://127.0.0.1:8000')
    server.serve_forever()
