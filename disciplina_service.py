
lista_disciplina = [
    {"id": 1, "nome": "Programação Web", "cargahoraria": "80", "semestre": "3"},
    {"id": 2, "nome": "Banco de Dados", "cargahoraria": "60", "semestre": "2"},
    {"id": 3, "nome": "Engenharia de Software", "cargahoraria": "60", "semestre": "4"},
]


def listar():
    return lista_disciplina


def cadastrar(nome, cargahoraria, semestre):
    # Sem banco de dados: o novo ID é o ID do último registro + 1
    if len(lista_disciplina) == 0:
        novo_id = 1
    else:
        ultimo = lista_disciplina[-1]
        novo_id = ultimo["id"] + 1

    disciplina = {
        "id": novo_id,
        "nome": nome,
        "cargahoraria": cargahoraria,
        "semestre": semestre
    }

    lista_disciplina.append(disciplina)
    return disciplina


def buscar(id_disciplina):
    for disciplina in lista_disciplina:
        if disciplina["id"] == id_disciplina:
            return disciplina

    return None


def editar(id_disciplina, nome, cargahoraria, semestre):
    disciplina = buscar(id_disciplina)

    if disciplina is not None:
        disciplina["nome"] = nome
        disciplina["cargahoraria"] = cargahoraria
        disciplina["semestre"] = semestre

    return disciplina

def remover(id_disciplina):
    disciplina = buscar(id_disciplina)
    if disciplina is not None:
        lista_disciplina.remove(disciplina)
    return disciplina
