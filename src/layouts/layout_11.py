"""
Layout 11 - Alteração de Limite de Funcionários
Alteração do limite de crédito do funcionário.

Baseado na especificação oficial do sistema Convcard.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout11Limite(LayoutBase):
    """
    Layout para alteração de limite de funcionários.
    7 campos conforme especificação oficial Convcard.
    
    | Ordem | Campo                        | Tipo         | Obrig | Descrição                           |
    |-------|------------------------------|--------------|-------|-------------------------------------|
    | 001   | layout                       | Enumeração   | Sim   | Fixo '11'                           |
    | 002   | codigoRede                   | Inteiro      | Sim   | Código da rede no sistema Convcard  |
    | 003   | identificacaoConveniada      | Alfanum(30)  | Sim   | CNPJ ou código conveniada           |
    | 004   | campo_desativado             | Alfanumérico | Não   | Campo desativado (vazio)            |
    | 005   | identificaoChaveFuncionario  | Enumeração   | Sim   | 1=Mat, 2=CPF, 3=RG, 4=Cartão, 5=Cód |
    | 006   | valorChaveFuncionario        | Alfanumérico | Sim   | Valor da chave do funcionário       |
    | 007   | limite                       | Decimal      | Sim   | Novo limite (99.99)                 |
    """
    
    CODIGO_LAYOUT = "11"
    NOME_LAYOUT = "Alteração de Limite"
    DESCRICAO = "Alteração do limite de crédito do funcionário"
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                        # 001 - Fixo "11"
        "codigoRede",                    # 002 - Obrigatório
        "identificacaoConveniada",       # 003 - Obrigatório
        "campo_desativado",              # 004 - Desativado (sempre vazio)
        "identificaoChaveFuncionario",   # 005 - Obrigatório (note: typo na spec original)
        "valorChaveFuncionario",         # 006 - Obrigatório
        "limite",                        # 007 - Obrigatório
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Colunas obrigatórias neste layout."""
        return [
            "codigoRede",
            "identificacaoConveniada",
            "identificaoChaveFuncionario",
            "valorChaveFuncionario",
            "limite",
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
        
        # Campo desativado - sempre vazio
        if campo == "campo_desativado":
            return ""
        
        # Identificador chave funcionário - enumeração 1-5
        if campo == "identificaoChaveFuncionario":
            # Aceita também o nome correto "identificadorChaveFuncionario"
            if not valor:
                valor = self._obter_valor(row, "identificadorChaveFuncionario", "")
            return Formatadores.formatar_identificador_chave(valor)
        
        # Valor chave funcionário - CPF ou matrícula
        if campo == "valorChaveFuncionario":
            valor_str = str(valor) if valor else ""
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor_str)
            if valor_limpo and valor_limpo.isdigit():
                return Formatadores.formatar_cpf(valor_limpo)
            return valor_str
        
        # Limite - decimal com 2 casas
        if campo == "limite":
            return Formatadores.formatar_decimal(valor) if valor else ""
        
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
