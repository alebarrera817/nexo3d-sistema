from flask import Flask, send_file, request
import os

app = Flask(__name__)

# Leer el HTML una vez
with open('index.html', 'r', encoding='utf-8') as f:
    HTML_CONTENT = f.read()

@app.route('/')
def home():
    return HTML_CONTENT

@app.route('/api/ventas', methods=['POST'])
def guardar_ventas():
    # Para futuro: guardar en base de datos
    return {'status': 'ok'}

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)