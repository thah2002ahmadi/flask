# blog_app.py

from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)
DB = "blog.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS posts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM posts")
    posts = c.fetchall()
    conn.close()

    return render_template_string('''
    <h2>📝 وبلاگ من</h2>
    <a href="/add">➕ افزودن پست جدید</a>
    <ul>
        {% for post in posts %}
        <li>
            <b>{{ post[1] }}</b><br>{{ post[2] }}<br>
            <a href="/delete/{{ post[0] }}">❌ حذف</a>
        </li><hr>
        {% endfor %}
    </ul>
    ''', posts=posts)

@app.route('/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("INSERT INTO posts (title, content) VALUES (?, ?)", (title, content))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template_string('''
    <h2>➕ افزودن پست جدید</h2>
    <form method="POST">
        عنوان: <input name="title"><br><br>
        متن:<br><textarea name="content" rows="4" cols="40"></textarea><br><br>
        <button type="submit">ارسال</button>
    </form>
    <a href="/">بازگشت</a>
    ''')

@app.route('/delete/<int:post_id>')
def delete_post(post_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("DELETE FROM posts WHERE id=?", (post_id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
