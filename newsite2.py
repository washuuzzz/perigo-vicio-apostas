from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import json
import plotly

app = Flask(__name__)

# --- ROTA DA PÁGINA INICIAL ---
@app.route('/')
def index():
    # 1. CRIAR OS DADOS DO GRÁFICO
    dados = {
        'Categoria': [
            'Taxas de serviço (Empresas)',
            'Gasto Total (Sem ganhos)',
            'Gasto Líquido (Perda Real)'
        ],
        'Valor (R$ bi)': [24.1, 68.2, 23.9],
        'Descrição': [
            'Dinheiro que fica com as casas de aposta',
            'Valor total apostado + taxas',
            'O que saiu do bolso e não voltou'
        ]
    }

    df = pd.DataFrame(dados)

    # 2. DESENHAR O GRÁFICO
    fig = px.bar(
        df,
        x='Categoria',
        y='Valor (R$ bi)',
        color='Categoria',
        text='Valor (R$ bi)',
        title='Estimativa de Gastos com Apostas (R$ Bilhões)',
        template='plotly_white'
    )

    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Arial", size=14, color="#12324a"),
        showlegend=False
    )
    fig.update_traces(texttemplate='%{text} Bi', textposition='outside')

    # Transforma em JSON para o HTML ler
    graphJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)

    return render_template('index.html', graphJSON=graphJSON)

# --- ROTA DA CALCULADORA (A Lógica Matemática) ---
@app.route('/calcular', methods=['POST'])
def calcular_risco():
    try:
        # Pega os dados que vieram do formulário HTML
        renda = float(request.form.get('renda'))
        aposta = float(request.form.get('aposta'))

        if renda <= 0:
            return "Erro: A renda deve ser maior que zero."

        # Cálculo da porcentagem comprometida
        porcentagem = (aposta / renda) * 100

        # Lógica de Classificação de Risco
        if porcentagem <= 5:
            nivel = "Risco Baixo (Recreativo)"
            msg = "Seus gastos parecem estar sob controle. Lembre-se: aposta é diversão, não investimento."
            cor = "#27ae60" # Verde
        elif 5 < porcentagem <= 20:
            nivel = "Alerta Amarelo (Preocupante)"
            msg = "Você está comprometendo uma parte importante do orçamento. Cuidado para não aumentar."
            cor = "#f39c12" # Laranja
        else:
            nivel = "ALTO RISCO (Perigo)"
            msg = "Seus gastos são insustentáveis. Isso é um forte indício de comportamento compulsivo. Procure ajuda."
            cor = "#c0392b" # Vermelho

        # Manda para a página de resultado
        return render_template(
            'resultado.html',
            pct=f"{porcentagem:.1f}",
            nivel_risco=nivel,
            mensagem_orientacao=msg,
            cor_texto=cor
        )

    except ValueError:
        return "Erro: Digite apenas números válidos (use ponto em vez de vírgula)."

# --- INICIALIZAÇÃO DO SERVIDOR ---
if __name__ == '__main__':
    app.run(debug=True)
