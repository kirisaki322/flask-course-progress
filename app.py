from flask import Flask, render_template

app = Flask(__name__)

TOPICS = (
    "Первое приложение Flask", "HTML, CSS и таблицы", "Тема 3", "Тема 4",
    "Тема 5", "Тема 6", "Тема 7", "Тема 8",
)

PROGRESS_ROWS = (
    ("Выполнение темы", ("100 %", "100 %")),
    ("Выполнение ДЗ", ("100 %", "100 %")),
    ("Комментарий", ("Главная страница Flask готова.", "Шаблон, стили и таблица готовы.")),
)


@app.get("/")
def home():
    return render_template("index.html", topics=TOPICS, progress_rows=PROGRESS_ROWS)
