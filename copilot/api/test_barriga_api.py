import pytest
import jwt
import datetime
from barriga_api import app, gerar_token, validar_token, SECRET_KEY


@pytest.fixture
def client():
    """Fixture que fornece um cliente de teste Flask."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture
def reset_data():
    """Fixture que reseta os dados antes de cada teste."""
    from barriga_api import contas
    contas.clear()
    yield
    contas.clear()


@pytest.fixture(scope="session")
def valid_token():
    """Fixture que fornece um token válido reutilizável ao longo da sessão."""
    return gerar_token("user@mail.com")


@pytest.fixture
def invalid_token():
    """Fixture que fornece um token inválido."""
    return "token_invalido"


class TestAuthentication:
    """Testes para autenticação e geração de tokens."""
    
    def test_gerar_token_sucesso(self):
        """Testa geração de token com sucesso."""
        token = gerar_token("user@mail.com")
        assert token is not None
        assert isinstance(token, str)
    
    def test_validar_token_valido(self):
        """Testa validação de token válido."""
        token = gerar_token("user@mail.com")
        email = validar_token(token)
        assert email == "user@mail.com"
    
    def test_validar_token_invalido(self):
        """Testa validação de token inválido."""
        email = validar_token("token_invalido")
        assert email is None
    
    def test_validar_token_expirado(self):
        """Testa validação de token expirado."""
        payload = {
            "email": "user@mail.com",
            "exp": datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=1)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        email = validar_token(token)
        assert email is None


class TestSignin:
    """Testes para o endpoint de signin."""
    
    def test_signin_credenciais_validas(self, client):
        """Testa signin com credenciais válidas."""
        response = client.post('/signin', json={
            'email': 'user@mail.com',
            'senha': '123456'
        })
        assert response.status_code == 200
        data = response.get_json()
        assert 'token' in data
    
    def test_signin_credenciais_invalidas_email_errado(self, client):
        """Testa signin com email incorreto."""
        response = client.post('/signin', json={
            'email': 'errado@mail.com',
            'senha': '123456'
        })
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Credenciais inválidas"
    
    def test_signin_credenciais_invalidas_senha_errada(self, client):
        """Testa signin com senha incorreta."""
        response = client.post('/signin', json={
            'email': 'user@mail.com',
            'senha': 'senha_errada'
        })
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Credenciais inválidas"
    
    def test_signin_sem_email(self, client):
        """Testa signin sem email."""
        response = client.post('/signin', json={
            'senha': '123456'
        })
        assert response.status_code == 401
    
    def test_signin_sem_senha(self, client):
        """Testa signin sem senha."""
        response = client.post('/signin', json={
            'email': 'user@mail.com'
        })
        assert response.status_code == 401


class TestCriarConta:
    """Testes para criar contas."""
    
    def test_criar_conta_sucesso(self, client, valid_token, reset_data):
        """Testa criação de conta com sucesso."""
        response = client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 201
        data = response.get_json()
        assert data['nome'] == 'Conta Corrente'
        assert data['id'] == 1
    
    def test_criar_conta_sem_token(self, client, reset_data):
        """Testa criação de conta sem token."""
        response = client.post('/contas', json={'nome': 'Conta Corrente'})
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_criar_conta_token_invalido(self, client, invalid_token, reset_data):
        """Testa criação de conta com token inválido."""
        response = client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {invalid_token}'}
        )
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_criar_conta_duplicada(self, client, valid_token, reset_data):
        """Testa criação de conta duplicada."""
        client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        response = client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 400
        data = response.get_json()
        assert data['error'] == "Conta já existe"
    
    def test_criar_multiplas_contas(self, client, valid_token, reset_data):
        """Testa criação de múltiplas contas."""
        contas_nomes = ['Conta Corrente', 'Conta Poupança', 'Conta Investimento']
        
        for idx, nome in enumerate(contas_nomes, 1):
            response = client.post('/contas', 
                json={'nome': nome},
                headers={'Authorization': f'Bearer {valid_token}'}
            )
            assert response.status_code == 201
            data = response.get_json()
            assert data['id'] == idx
            assert data['nome'] == nome


class TestListarContas:
    """Testes para listar contas."""
    
    def test_listar_contas_vazia(self, client, valid_token, reset_data):
        """Testa listagem de contas quando não há nenhuma."""
        response = client.get('/contas', headers={'Authorization': f'Bearer {valid_token}'})
        assert response.status_code == 200
        data = response.get_json()
        assert data == []
    
    def test_listar_contas_sem_token(self, client, reset_data):
        """Testa listagem de contas sem token."""
        response = client.get('/contas')
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_listar_contas_token_invalido(self, client, invalid_token, reset_data):
        """Testa listagem de contas com token inválido."""
        response = client.get('/contas', headers={'Authorization': f'Bearer {invalid_token}'})
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_listar_contas_com_dados(self, client, valid_token, reset_data):
        """Testa listagem de contas com dados."""
        client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        client.post('/contas', 
            json={'nome': 'Conta Poupança'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        
        response = client.get('/contas', headers={'Authorization': f'Bearer {valid_token}'})
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]['nome'] == 'Conta Corrente'
        assert data[1]['nome'] == 'Conta Poupança'


class TestAtualizarConta:
    """Testes para atualizar contas."""
    
    def test_atualizar_conta_sucesso(self, client, valid_token, reset_data):
        """Testa atualização de conta com sucesso."""
        create_response = client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        conta_id = create_response.get_json()['id']
        
        response = client.put(f'/contas/{conta_id}', 
            json={'nome': 'Conta Corrente Atualizada'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 200
        data = response.get_json()
        assert data['nome'] == 'Conta Corrente Atualizada'
    
    def test_atualizar_conta_sem_token(self, client, reset_data):
        """Testa atualização de conta sem token."""
        response = client.put('/contas/1', json={'nome': 'Conta Atualizada'})
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_atualizar_conta_nao_encontrada(self, client, valid_token, reset_data):
        """Testa atualização de conta que não existe."""
        response = client.put('/contas/999', 
            json={'nome': 'Conta Atualizada'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 404
        data = response.get_json()
        assert data['error'] == "Conta não encontrada"
    
    def test_atualizar_conta_token_invalido(self, client, invalid_token, reset_data):
        """Testa atualização de conta com token inválido."""
        response = client.put('/contas/1', 
            json={'nome': 'Conta Atualizada'},
            headers={'Authorization': f'Bearer {invalid_token}'}
        )
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"


class TestRemoverConta:
    """Testes para remover contas."""
    
    def test_remover_conta_sucesso(self, client, valid_token, reset_data):
        """Testa remoção de conta com sucesso."""
        create_response = client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        conta_id = create_response.get_json()['id']
        
        response = client.delete(f'/contas/{conta_id}', 
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 204
    
    def test_remover_conta_sem_token(self, client, reset_data):
        """Testa remoção de conta sem token."""
        response = client.delete('/contas/1')
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_remover_conta_nao_encontrada(self, client, valid_token, reset_data):
        """Testa remoção de conta que não existe."""
        response = client.delete('/contas/999', 
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 404
        data = response.get_json()
        assert data['error'] == "Conta não encontrada"
    
    def test_remover_conta_token_invalido(self, client, invalid_token, reset_data):
        """Testa remoção de conta com token inválido."""
        response = client.delete('/contas/1', 
            headers={'Authorization': f'Bearer {invalid_token}'}
        )
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_remover_multiplas_contas(self, client, valid_token, reset_data):
        """Testa remoção de múltiplas contas."""
        ids = []
        for nome in ['Conta 1', 'Conta 2', 'Conta 3']:
            response = client.post('/contas', 
                json={'nome': nome},
                headers={'Authorization': f'Bearer {valid_token}'}
            )
            ids.append(response.get_json()['id'])
        
        response = client.delete(f'/contas/{ids[0]}', 
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 204
        
        response = client.get('/contas', headers={'Authorization': f'Bearer {valid_token}'})
        data = response.get_json()
        assert len(data) == 2


class TestReset:
    """Testes para reset de contas."""
    
    def test_reset_sucesso(self, client, valid_token, reset_data):
        """Testa reset de contas com sucesso."""
        for nome in ['Conta 1', 'Conta 2']:
            client.post('/contas', 
                json={'nome': nome},
                headers={'Authorization': f'Bearer {valid_token}'}
            )
        
        response = client.get('/reset', headers={'Authorization': f'Bearer {valid_token}'})
        assert response.status_code == 200
        data = response.get_json()
        assert data['message'] == "Contas resetadas"
        
        response = client.get('/contas', headers={'Authorization': f'Bearer {valid_token}'})
        data = response.get_json()
        assert data == []
    
    def test_reset_sem_token(self, client, reset_data):
        """Testa reset sem token."""
        response = client.get('/reset')
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"
    
    def test_reset_token_invalido(self, client, invalid_token, reset_data):
        """Testa reset com token inválido."""
        response = client.get('/reset', headers={'Authorization': f'Bearer {invalid_token}'})
        assert response.status_code == 401
        data = response.get_json()
        assert data['error'] == "Token inválido"


class TestFluxoCompleto:
    """Testes de fluxo completo da aplicação."""
    
    def test_fluxo_completo_crud(self, client, valid_token, reset_data):
        """Testa um fluxo completo de CRUD."""
        response = client.post('/contas', 
            json={'nome': 'Conta Corrente'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 201
        conta_id = response.get_json()['id']
        
        response = client.get('/contas', headers={'Authorization': f'Bearer {valid_token}'})
        assert response.status_code == 200
        assert len(response.get_json()) == 1
        
        response = client.put(f'/contas/{conta_id}', 
            json={'nome': 'Conta Poupança'},
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 200
        assert response.get_json()['nome'] == 'Conta Poupança'
        
        response = client.delete(f'/contas/{conta_id}', 
            headers={'Authorization': f'Bearer {valid_token}'}
        )
        assert response.status_code == 204
        
        response = client.get('/contas', headers={'Authorization': f'Bearer {valid_token}'})
        assert response.status_code == 200
        assert len(response.get_json()) == 0
