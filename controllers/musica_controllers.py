from models.musica_models import Musica  # Importa o modelo Funcionario
from db import db  # Importa a conexão com o banco de dados
import json
from flask import make_response, request

# Função para obter todos os funcionários
def get_musica():
    Musica = Musica.query.all()  # Busca todos os funcionários no banco de dados
    
    if not Musica:  # Verifica se a lista de funcionários está vazia
        response = make_response(
            json.dumps({
                'mensagem': 'Nenhuma musica encontrada.',
                'dados': []  # Nenhum funcionário encontrado
            }, ensure_ascii=False, sort_keys=False)
        )
    else:
        response = make_response(
            json.dumps({
                'mensagem': 'Lista de funcionários.',
                'dados': [musica.json() for musica in musica]  # Converte os objetos de funcionário para JSON
            }, ensure_ascii=False, sort_keys=False)  # Mantém caracteres especiais corretamente formatados
        )
    
    response.headers['Content-Type'] = 'application/json'  # Define o tipo de conteúdo como JSON
    return response

# Função para criar um novo funcionário
def create_musica(musica_data):
    # Valida se todos os campos obrigatórios foram fornecidos
    if not all(key in musica_data for key in ['nome', 'artista', 'genero']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. Nome, artista e genero são obrigatórios.'}, ensure_ascii=False),
            400  # Código HTTP 400 para requisição inválida
        )
        response.headers['Content-Type'] = 'application/json'  # Garante que a resposta seja em JSON
        return response
    
    # Se os dados forem válidos, cria o novo funcionário
    novo_funcionario = musica(
        nome=musica_data['nome'],
        artista=musica_data['artista'],
        genero=musica_data['genero']
    )
    
    db.session.add(nova_musica)  # Adiciona o novo funcionário ao banco de dados
    db.session.commit()  # Confirma a transação no banco

    # Resposta de sucesso com os dados do novo funcionário
    response = make_response(
        json.dumps({
            'mensagem': 'musica cadastrada com sucesso.',
            'musica': nova_musica.json()  # Retorna os dados do funcionário cadastrado
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
    return response

# Função para atualizar um funcionário por ID
def update_musica(musica_id, musica_data):
    musica = musica.query.get(musica_id)  # Busca o funcionário pelo ID

    if not musica:  # Se o funcionário não for encontrado, retorna erro
        response = make_response(
            json.dumps({'mensagem': 'musica não encontrada.'}, ensure_ascii=False),
            404  # Código HTTP 404 para "Não encontrado"
        )
        response.headers['Content-Type'] = 'application/json'  # Garante que a resposta seja em JSON
        return response

    # Valida se todos os campos obrigatórios foram fornecidos
    if not all(key in musica_data for key in ['nome', 'artista', 'genero']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. Nome, artista e genero são obrigatórios.'}, ensure_ascii=False),
            400  # Código HTTP 400 para requisição inválida
        )
        response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
        return response

    # Atualiza os dados do funcionário
    musica.nome = musica_data['nome']
    musica.artista = musica_data['artista']
    musica.genero = musica_data['genero']

    db.session.commit()  # Confirma a atualização no banco de dados

    # Retorna a resposta com os dados do funcionário atualizado
    response = make_response(
        json.dumps({
            'mensagem': 'Musica atualizado com sucesso.',
            'musica': musica.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
    return response

# Função para excluir um funcionário por ID com confirmação via parâmetro

def delete_musica(musica_id):
    confirmacao = request.args.get('confirmacao')  # Obtém o parâmetro de confirmação da URL

    if confirmacao != 'true':  # Se a confirmação não for enviada corretamente
        response = make_response(
            json.dumps({'mensagem': 'Confirmação necessária para excluir a musica.'}, ensure_ascii=False),
            400  # Código HTTP 400 para "Requisição inválida"
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    musica = musica.query.get(musica_id)  # Busca o funcionário pelo ID
    if not musica:  # Se o funcionário não for encontrado, retorna erro
        response = make_response(
            json.dumps({'mensagem': 'Musica não encontrada.'}, ensure_ascii=False),
            404  # Código HTTP 404 para "Não encontrado"
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    db.session.delete(musica)  # Remove o funcionário do banco de dados
    db.session.commit()  # Confirma a exclusão

    # Retorna a resposta com a mensagem de sucesso
    response = make_response(
        json.dumps({'mensagem': 'Musica excluída com sucesso.'}, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response
