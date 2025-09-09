# pip install flask

from flask import Flask, request, make_response, jsonify

# importacao dq base de dados 
from Nhonho import Carros

#modulo que sobe a api localmente
app = Flask('Carros')

#metodo 1 - visualizacao de dados metodo GET
# 1 - oque esse metodo vai fazer?
# 2 - aonde ele vai fazer?
@app.route('/veiculares', methods=['GET'])
def get_Carros():
    return Carros

# metodo visualizacao de dados por id (get)
@app.route('/veiculares/<int:id_pam>', methods=['GET'])
def get_Carros_id(id_pam):
    for carro in Carros:
        if carro.get('id') == id_pam:
            return jsonify(carro)

# metodo 2 - criar novos registros (post)
# verificar os dados que estao sendo passados na requisicao e armazrnar em nossa base 

@app.route('/veiculares', methods=['POST'])
def criar_carro():
    car = request.json
    Carros.append(car)
    return make_response(
        jsonify(
            mensagem = 'Carro cadastrado com sucesso',
            veiculares = car
        )  
    )


# metodo 3 - deletar registros (delete)
@app.route('/veiculares/<int:id>', methods=['DELETE'])
def excluir_carro(id):
    for indice, carro in enumerate(Carros):
        if carro.get(id) == id:
            del Carros[indice]
            return jsonify(
                {'mensagem':"Carro excluido com sucesso"}
            )


# metodo 4 - editar os registros (PUT)
@app.route('/veiculares/<int:id>', methods = ['PUT'])
def atualizar_dados(id):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id:
            Carros[indice].update(carro_alterado)
            return jsonify(
                Carros[indice]
                )




app.run(port=5000, host='localhost', debug=True)