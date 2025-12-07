from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


posts = [
    {'id': 1, 'title': 'Первая статья', 'content': 'Это содержание первой статьи.'},
    {'id': 2, 'title': 'Вторая статья', 'content': 'Содержание второй статьи.'}
]
next_id = 3

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/posts')
def posts_list():
    return render_template('posts.html', posts=posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    post = next((item for item in posts if item['id'] == post_id), None)
    if post:
        return render_template('post.html', post=post)
    else:
        return "Статья не найдена", 404

@app.route('/add_post', methods=['GET', 'POST'])
def add_post():
    global next_id
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        new_post = {'id': next_id, 'title': title, 'content': content}
        posts.append(new_post)
        next_id += 1
        return redirect(url_for('posts_list'))
    return render_template('add_post.html')

if __name__ == '__main__':
    app.run(debug=True)


