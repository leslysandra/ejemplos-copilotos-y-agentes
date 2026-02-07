# legacy_api.py - Código "malo" para refactorizar
import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route('/users', methods=['GET', 'POST'])
def users():
    if request.method == 'GET':
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users")
        users = c.fetchall()
        conn.close()
        return {'users': users}
    else:
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        name = request.json['name']
        email = request.json['email']
        c.execute(f"INSERT INTO users (name, email) VALUES ('{name}', '{email}')")
        conn.commit()
        conn.close()
        return {'status': 'ok'}

@app.route('/users/<id>', methods=['GET', 'DELETE'])
def user(id):
    if request.method == 'GET':
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute(f"SELECT * FROM users WHERE id = {id}")
        user = c.fetchone()
        conn.close()
        return {'user': user}
    else:
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute(f"DELETE FROM users WHERE id = {id}")
        conn.commit()
        conn.close()
        return {'status': 'deleted'}

if __name__ == '__main__':
    app.run(debug=True)