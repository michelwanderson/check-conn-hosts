from flask import Flask, jsonify
from connectivity import testar_conectividade

app = Flask(__name__)

# Exemplo: /check/google/80
@app.route('/check/<host>/<int:port>', methods=['GET'])
def check_conectividade(host, port):
    resultado = testar_conectividade(host, port)
    return jsonify(resultado)




@app.route('/check/<host>/<int:port1>/<int:port2>', methods=['GET'])
def check_conectividade_portas(host, port1, port2):
    resultados = []

    for idx, r in enumerate([port1, port2], start=1):
        resultado = testar_conectividade(host, r)
        resultado["id"] = idx
        resultados.append(resultado)

    return jsonify(resultados)



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)