from flask import Blueprint, request 
from controllers.musica_controllers import (
    get_musica,
    create_musica,
    update_musica,
    delete_musica
)
# Define um Blueprint para as rotas de "Funcionario"
musica_routes = Blueprint('musica_routes', __name__)  

# Rota para listar todos os funcionários (GET)
@musica_routes.route('/Musica', methods=['GET'])
def musica_get():
    return get_musica()


# Rota para criar um novo funcionário (POST)
@musica_routes.route('/Musica', methods=['POST'])
def musica_post():
    return create_musica(request.json)

# Rota para atualizar um funcionário pelo ID (PUT)
@musica_routes.route('/Musica/<int:musica_id>', methods=['PUT'])
def musica_put(musica_id):
    return update_musica(musica_id, request.json)

# Rota para excluir um funcionário pelo ID (DELETE)
@musica_routes.route('/Musica/<int:musica_id>', methods=['DELETE'])
def musica_delete(musica_id):
    return delete_musica(musica_id)
