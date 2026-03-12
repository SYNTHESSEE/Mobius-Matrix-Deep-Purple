import tornado.ioloop
import tornado.web
import webbrowser

class IndexHandler(tornado.web.RequestHandler):
    def get(self):
        self.write("""
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Mobius Matrix: Deep Purple (Flawless Version)</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            background: #050005;
            overflow: hidden;
            /* Избегаем возможных скачков скролла */
        }
        canvas {
            display: block;
        }
    </style>
</head>
<body>
    <canvas id="canvas"></canvas>
    <script>
        const canvas = document.getElementById('canvas');
        const ctx = canvas.getContext('2d');

        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;

        // Набор символов: классическая матрица
        const characters = "0123456789アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン";
        const fontSize = 18;
        const columns = Math.floor(canvas.width / fontSize) + 1; // Учитываем краевые границы
        const drops =[];

        // Инициализация всех столбцов-капель за верхней границей
        for (let x = 0; x < columns; x++) {
            drops[x] = 1;
        }

        function draw() {
            // Именно здесь образуется шлейф (отказ от рандомной альфы внутри самих символов).
            // Альфа 0.05 дает более длинные и плавные шлейфы, 0.1 — более короткие.
            ctx.fillStyle = "rgba(5, 0, 5, 0.05)";
            ctx.shadowBlur = 0; // Сбрасываем тени, чтобы фон затирал старые свечения без грязи!
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            ctx.font = fontSize + "px monospace";

            for (let i = 0; i < drops.length; i++) {
                const text = characters.charAt(Math.floor(Math.random() * characters.length));
                
                // Логика отрисовки "головы" (head) капли и тела
                if (Math.random() > 0.96) {
                    // Искорка (одиночный, яркий белый символ в колонке)
                    ctx.fillStyle = "#ffffff";
                    ctx.shadowBlur = 15; // Яркое неоновое свечение для избранных
                    ctx.shadowColor = "#d000ff";
                } else {
                    // Интенсивный фиолетовый. Хвосты градиентов сформируются САМИ 
                    // за счет полупрозрачного fillRect() в начале функции! Больше не нужно Math.random().
                    ctx.fillStyle = "#9d00ff"; 
                    ctx.shadowBlur = 0; 
                }

                ctx.fillText(text, i * fontSize, drops[i] * fontSize);

                // Случайный "обрыв" дождя по достижении дна — заставляет струи падать неравномерно
                if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
                    drops[i] = 0;
                }
                
                drops[i]++;
            }
        }

        window.addEventListener('resize', () => {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
            // Пересчитываем кол-во колонн на случай расширения экрана
            const newColumns = Math.floor(canvas.width / fontSize) + 1;
            while(drops.length < newColumns) {
                drops.push(Math.random() * canvas.height / fontSize); // Генерируем новые на случайной высоте
            }
        });

        // 33мс дает плавные 30 fps
        setInterval(draw, 33);
    </script>
</body>
</html>
        """)

if __name__ == "__main__":
    port = 8080
    app = tornado.web.Application([(r"/", IndexHandler)])
    app.listen(port)
    print(f"[*] Визуальное Ядро Мёбиус активно: http://localhost:{port}")
    # Автоматическое открытие браузера
    webbrowser.open(f"http://localhost:{port}")
    tornado.ioloop.IOLoop.current().start()
