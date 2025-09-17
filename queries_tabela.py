from sqlite3 import connect

def criar_tabela_alunos():
	conn = connect("gym.db")

	cur = conn.cursor()
	query_create_table = """
		CREATE TABLE "alunos" (
		"id" INTEGER PRIMARY KEY AUTOINCREMENT,
		"nome" VARCHAR(50) NOT NULL,
		"faixa" VARCHAR(50) NOT NULL,
		"idade" INTEGER NOT NULL,
		"plano" VARCHAR(50) NOT NULL
		);
	"""

	cur.execute(query_create_table)

	conn.commit()
	conn.close()


def inserir_aluno(nome, faixa, idade, plano):
	conn = connect("gym.db")

	cur = conn.cursor()
	query_insert_aluno = f"""
		INSERT INTO alunos (nome, faixa, idade, plano) VALUES
		('{nome}', '{faixa}', {idade}, '{plano}');
	"""
	cur.execute(query_insert_aluno)

	conn.commit()
	conn.close()



def ler_alunos():
	conn = connect("gym.db")
	cur = conn.cursor()

	query_select_alunos = "SELECT * FROM alunos;"
	cur.execute(query_select_alunos)
	alunos = cur.fetchall()
	conn.close()	

	return alunos




def ler_aluno_by_id(aluno_id):
	conn = connect("gym.db")
	cur = conn.cursor()

	query_select_aluno = f"SELECT * FROM alunos WHERE id = {aluno_id};"
	cur.execute(query_select_aluno)
	aluno = cur.fetchone()
	conn.close()    

	return aluno


def atualizar_aluno(aluno_id, nome, faixa, idade, plano):
	conn = connect("gym.db")
	cur = conn.cursor()

	query_update_aluno = f"""
		UPDATE alunos
		SET nome = '{nome}', faixa = '{faixa}', idade = {idade}, plano = '{plano}'
		WHERE id = {aluno_id};
	"""
	cur.execute(query_update_aluno)

	conn.commit()
	conn.close()

def deletar_aluno(aluno_id):
	conn = connect("gym.db")
	cur = conn.cursor()

	query_delete_aluno = f"DELETE FROM alunos WHERE id = {aluno_id};"
	cur.execute(query_delete_aluno)

	conn.commit()
	conn.close()