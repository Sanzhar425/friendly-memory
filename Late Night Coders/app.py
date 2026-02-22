from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 1. Дерекқор файлына жол көрсету
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 2. Кітаптар кестесінің моделі (SQL-дегі кестемен бірдей болуы керек)
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)

# 3. Мәліметтерді ОҚУ (READ - GET сұранысы)
@app.route('/api/books', methods=['GET'])
def get_books():
    books = Book.query.all() # Базадағы барлық кітапты алу
    output = []
    for book in books:
        output.append({'id': book.id, 'title': book.title, 'author': book.author})
    return jsonify({"books": output})

# 4. Жаңа кітап ҚОСУ (CREATE - POST сұранысы)
@app.route('/api/books', methods=['POST'])
def add_book():
    data = request.get_json()
    new_book = Book(title=data['title'], author=data['author'])
    db.session.add(new_book)
    db.session.commit() # Өзгерісті сақтау
    return jsonify({"message": "Кітап сәтті қосылды!"}), 201

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Бұл команда базада жоқ кестелерді автоматты түрде құрады
    app.run(debug=True)
    app.run(debug=True, port=5000)