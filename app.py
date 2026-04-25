from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Словарь для хранения записей дневника (ключ: заголовок, значение: текст)
# Начальные данные для вывода (согласно заданию: 01, 04, 05, 02, 03)
programmer_notes = {
    "Запись 01": "Сегодня разобрался с маршрутизацией в Flask. Это оказалось проще, чем я думал.",
    "Запись 04": "Начал изучать наследование шаблонов Jinja2. Структура проекта стала чище.",
    "Запись 05": "Понял разницу между GET и POST запросами. Форма работает корректно.",
    "Запись 02": "Освоил базовые теги HTML5. Страница выглядит современно.",
    "Запись 03": "CSS-стили подключены. Фон и шрифты изменены по ТЗ."
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/notes', methods=['GET', 'POST'])
def notes():
    # Обработка отправки формы (POST запрос)
    if request.method == 'POST':
        title = request.form.get('title')
        text = request.form.get('text')
        if title and text:
            programmer_notes[title] = text
            return redirect(url_for('notes'))
    # Отображение страницы (GET запрос)
    return render_template('notes.html', notes=programmer_notes)

if __name__ == '__main__':
    app.run(debug=True)