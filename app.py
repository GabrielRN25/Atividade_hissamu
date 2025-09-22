from flask import Flask, request, render_template
import time

app = Flask(__name__)

# --- Função de busca binária ---
def busca_binaria(lista, alvo):
    esquerda, direita = 0, len(lista) - 1
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return -1

# --- Rota principal ---
@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        try:
            alvo = int(request.form["informacao"])
            arquivo = request.files["arquivo"]

            # Ler o arquivo enviado e montar a lista de inteiros
            lista = [int(l.strip()) for l in arquivo.read().decode("utf-8").splitlines()]

            # Executar busca
            tempo_inicial = time.perf_counter()
            pos = busca_binaria(lista, alvo)
            tempo_final = time.perf_counter()

            if pos != -1:
                resultado = f"Elemento encontrado no índice: {pos}"
            else:
                resultado = "Elemento não encontrado."
            resultado += f"<br>⏱ Tempo de execução: {tempo_final - tempo_inicial:.6f} segundos"
        except Exception as e:
            resultado = f"Erro: {str(e)}"

    return render_template("Atividade2.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
