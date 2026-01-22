"""
Layout 10 - Perda ou Roubo
Comunicação de perda ou roubo de cartão.

Baseado na especificação enviada pelo usuário.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout10PerdaRoubo(LayoutBase):
    """
    Layout para comunicação de perda ou roubo de cartão.
    """
    
    CODIGO_LAYOUT = "10"
    NOME_LAYOUT = "Perda ou Roubo"
    DESCRICAO = "Comunicação de perda ou roubo de cartão"
    
    # Lista de todos os campos na ordem correta
    CAMPOS = [
        "layout",                     # 001 - Fixo "10"
        "codigoRede",                 # 002 - Obrigatório
        "identificacaoConveniada",    # 003 - Obrigatório
        "identificadorChaveFuncionario", # 004 - Obrigatório
        "valorChaveFuncionario",      # 005 - Obrigatório
        "motivoPerdaOuRoubo",         # 006 - Opcional
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Colunas obrigatórias conforme especificação."""
        return [
            "codigoRede",
            "identificacaoConveniada",
            "identificadorChaveFuncionario",
            "valorChaveFuncionario",
        ]
    
    def _formatar_campo(self, row: pd.Series, campo: str) -> str:
        """
        Formata um campo específico usando os formatadores universais.
        """
        valor = self._obter_valor(row, campo, "")
        
        # Campo fixo - layout
        if campo == "layout":
            return self.CODIGO_LAYOUT
        
        # Código da rede - inteiro
        if campo == "codigoRede":
            return Formatadores.formatar_codigo_rede(valor)
        
        # Identificação conveniada - CNPJ ou código (max 30)
        if campo == "identificacaoConveniada":
            return Formatadores.formatar_identificacao_conveniada(valor, 30)
        
        # Identificador chave funcionário - enumeração 1-5
        if campo == "identificadorChaveFuncionario":
            return Formatadores.formatar_identificador_chave(valor)
        
        # Valor chave funcionário
        if campo == "valorChaveFuncionario":
            valor_str = str(valor) if valor else ""
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor_str)
            # Se for apenas números e parecer CPF (11 digitos) ou algo assim, formatar?
            # O exemplo do layout 04 usa formatar_cpf se for digitos.
            # O exemplo dado aqui é "MAT-123", que não é digito.
            if valor_limpo and valor_limpo.isdigit():
                 # Se for CPF (11)
                 if len(valor_limpo) == 11:
                     return Formatadores.formatar_cpf(valor_limpo)
            return valor_str
        
        # Motivo perda ou roubo - S/N
        if campo == "motivoPerdaOuRoubo":
            # Opcional, default N? Ou vazio?
            # Layout diz: Se o sistema deve considerar que houve perda/roubo. 'S' - Sim; 'N' - Não;
            # Se vier vazio, assumimos N?
            return Formatadores.formatar_flag_sim_nao(valor, "N")
            
        return str(valor) if valor else ""

    def processar(self) -> str:
        """
        Processa os dados e gera o conteúdo do arquivo TXT.
        """
        linhas = []
        
        for _, row in self.dados.iterrows():
            campos_formatados = []
            
            for campo in self.CAMPOS:
                valor_formatado = self._formatar_campo(row, campo)
                campos_formatados.append(valor_formatado)
            
            linha = self.DELIMITADOR.join(campos_formatados)
            linhas.append(linha)
        
        return "\n".join(linhas)
    
    def processar_para_json(self) -> List[dict]:
        """
        Processa os dados para formato JSON.
        """
        resultado = []
        
        for _, row in self.dados.iterrows():
            registro = {}
            
            for campo in self.CAMPOS:
                registro[campo] = self._formatar_campo(row, campo)
            
            resultado.append(registro)
        
        return resultado
