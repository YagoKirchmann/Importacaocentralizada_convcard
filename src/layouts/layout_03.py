"""
Layout 03 - Lançamento de Créditos
Lançamento de créditos para funcionários.

Baseado na especificação oficial do sistema Convcard.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout03Creditos(LayoutBase):
    """
    Layout para lançamento de créditos.
    10 campos conforme especificação oficial Convcard.
    """
    
    CODIGO_LAYOUT = "03"
    NOME_LAYOUT = "Lançamento de Créditos"
    DESCRICAO = "Lançamento de créditos para funcionários"
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                        # 001 - Fixo "03"
        "codigoRede",                    # 002 - Obrigatório
        "identificacaoConveniada",       # 003 - Obrigatório
        "mesReferencia",                 # 004 - Obrigatório
        "anoReferencia",                 # 005 - Obrigatório
        "identificadorChaveFuncionario", # 006 - Obrigatório
        "valorChaveFuncionario",         # 007 - Obrigatório
        "cancelarCreditos",              # 008 - Opcional (default N)
        "valorCredito",                  # 009 - Obrigatório
        "dataLiberacao",                 # 010 - Opcional
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Colunas obrigatórias conforme especificação oficial."""
        return [
            "codigoRede",
            "identificacaoConveniada",
            "mesReferencia",
            "anoReferencia",
            "identificadorChaveFuncionario",
            "valorChaveFuncionario",
            "valorCredito",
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
        
        # Mês de referência - 01-12, com zero à esquerda
        if campo == "mesReferencia":
            if valor:
                try:
                    mes = int(float(valor))
                    return str(mes).zfill(2)
                except:
                    return str(valor)[:2]
            return ""
        
        # Ano de referência - inteiro
        if campo == "anoReferencia":
            return Formatadores.formatar_inteiro(valor)
        
        # Identificador chave funcionário - enumeração 1-5
        if campo == "identificadorChaveFuncionario":
            return Formatadores.formatar_identificador_chave(valor)
        
        # Valor chave funcionário - CPF ou matrícula
        if campo == "valorChaveFuncionario":
            valor_str = str(valor) if valor else ""
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor_str)
            if valor_limpo and valor_limpo.isdigit():
                return Formatadores.formatar_cpf(valor_limpo)
            return valor_str
        
        # Cancelar créditos - S/N (default N)
        if campo == "cancelarCreditos":
            return Formatadores.formatar_flag_sim_nao(valor, "N")
        
        # Valor crédito - decimal
        if campo == "valorCredito":
            return Formatadores.formatar_decimal(valor) if valor else ""
        
        # Data liberação - dd-MM-yyyy
        if campo == "dataLiberacao":
            return Formatadores.formatar_data(valor)
        
        # Campos genéricos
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
