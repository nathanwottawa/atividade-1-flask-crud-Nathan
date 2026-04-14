from flask import Flask, render_template, request, redirect

app = Flask(__name__)

alunos = []
contador_id = 1

@app.route('/')
def index():
    return render_template('index.html', alunos=alunos)

@app.route('/create', methods=['GET', 'POST'])
def create():
    global contador_id

    if request.method == 'POST':
        nome = request.form['nome']
        idade = request.form['idade']
        plano = request.form['plano']
        peso = request.form['peso']

        aluno = {
            'id': contador_id,
            'nome': nome,
            'idade': idade,
            'plano': plano,
            'peso': peso
        }

        alunos.append(aluno)
        contador_id += 1

        return redirect('/')

    return render_template('create.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    aluno = next((a for a in alunos if a['id'] == id), None)

    if request.method == 'POST':
        aluno['nome'] = request.form['nome']
        aluno['idade'] = request.form['idade']
        aluno['plano'] = request.form['plano']
        aluno['peso'] = request.form['peso']

        return redirect('/')

    return render_template('edit.html', aluno=aluno)

@app.route('/delete/<int:id>')
def delete(id):
    global alunos
    alunos = [a for a in alunos if a['id'] != id]

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)