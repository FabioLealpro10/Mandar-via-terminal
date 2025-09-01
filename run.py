import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
import pandas as pd

class Pagina:
    def __init__(self, caminho_arquivo,):
        self.base_dados = pd.read_csv(caminho_arquivo, sep=';', low_memory=False, encoding='latin1')
        st.title("Gráficos")

        st.write(f'Quantidade de Inscritos: {len(self.base_dados)} ')


    def nota_da_prova_objetiva(self):  # faço uma filtragem dos valures nulos?
        ordem = ['NU_NOTA_CN', 'NU_NOTA_CH', 'NU_NOTA_MT']
        colunas = ['Notas de Ciências da Natureza', 'Notas de Ciências Humanas', 'Notas de Matemática']
        notas_base_dados = self.base_dados[ordem]
        # Renomeia as colunas para nomes mais amigáveis
        notas_base_dados.columns = colunas
        # Transforma o DataFrame para o formato longo

        plt.figure(figsize=(14, 8))
        sns.boxplot(data=notas_base_dados, palette="Set3")

        plt.xlabel('Disciplinas')
        plt.ylabel('Notas')
        st.pyplot(plt)
        #aluno_acima_media = self.base_dados[self.base_dados['NU_NOTA_MT'] > 800]
        #st.write(aluno_acima_media)

    def mostrar_graficos_liguagens(self):
        linguas = ['Inglês', 'Espanhol']
        # conta a quantidade de 1 e 0 estao na coluna TP_LINGUA
        qdt_linguaInglesa = len(self.base_dados[self.base_dados['TP_LINGUA'] == 0])  # 0 ingles
        qdt_linguaEspanhou = len(self.base_dados[self.base_dados['TP_LINGUA'] == 1])  # 1 espanhou
        valores = [qdt_linguaInglesa, qdt_linguaEspanhou]
        df_lingua = pd.DataFrame({
            'Lingua': linguas,
            'Estudantes escritos': valores
        })
        grafico_lingua = px.pie(df_lingua, names='Lingua', values='Estudantes escritos', width=300, height=300, title=' ', hole=0.0)
        grafico_lingua.update_traces(textinfo='percent+label')
        grafico_lingua.update_layout(title_x=0.0)
        st.plotly_chart(grafico_lingua, use_container_width=True)
        #st.write(self.base_dados['TP_LINGUA'])

    def mostrar_graficos_fezeram_redacao(self):
        self.base_dados = self.base_dados
        compareceram = ['Pesentes', 'Ausentes']
        qdt_ausente = self.base_dados['TP_STATUS_REDACAO'].isna().sum()  # ausente
        qdt_presente = len(self.base_dados) - qdt_ausente  # presente
        valores = [qdt_presente, qdt_ausente]
        df_redacao = pd.DataFrame({
            'Alunos': compareceram,
            'Inscritos': valores
        })
        grafico_redacao = px.pie(df_redacao, names='Alunos', values='Inscritos', title='  ',  hole=0.0, color_discrete_sequence=["#4643DF", '#EF553B'])
        grafico_redacao.update_traces(textinfo='percent+label')
        grafico_redacao.update_layout(title_x=0.1)
        st.plotly_chart(grafico_redacao, use_container_width=True)
        #st.write(valores)
        #st.write(self.base_dados['TP_STATUS_REDACAO'])

    def resumo(self, txt1, txt2):
        with st.expander(txt1):
            coluna1, coluna2 = st.columns([4, 2])
            with coluna1:
                self.nota_da_prova_objetiva()
            with coluna2:
                self.mostrar_graficos_liguagens()
        with st.expander(txt2):
            self.mostrar_graficos_fezeram_redacao()

    def detalhe(self):
        st.write("Deta he")

    def execute(self):
        resumo, detalhe = st.tabs(['Resumo', 'Detalhe'])
        with resumo:
            self.resumo('Prova Objetiva', 'Redação')
        with detalhe:
            self.detalhe()


pagina = Pagina('/home/isack/Área de Trabalho/Fabio Leal/python/PROJETO_EXTENCAO/itacoatiara2018.csv')
pagina.execute()