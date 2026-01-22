"""
Layout 08 - Importação Captação de Crédito
Lançamento de captação de crédito para funcionários.

Baseado na especificação oficial do sistema Convcard.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout08Captacao(LayoutBase):
    """
    Layout para importação de captação de crédito.
    7 campos conforme especificação oficial Convcard.
    
    | Ordem | Campo                        | Tipo         | Obrig | Descrição                           |
    |-------|------------------------------|--------------|-------|-------------------------------------|
    | 001   | layout                       | Enumeração   | Sim   | Fixo '08'                           |
    | 002   | codigoRede                   | Inteiro      | Sim   | Código da rede no sistema Convcard  |
    | 003   | identificacaoConveniada      | Alfanum(30)  | Sim   | CNPJ ou código conveniada           |
    | 004   | identificadorChaveFuncionario| Enumeração   | Sim   | 1=Mat, 2=CPF, 3=RG, 4=Cartão, 5=Cód |
    | 005   | valorChaveFuncionario        | Alfanumérico | Sim   | Valor da chave do funcionário       |
    | 006   | tipoLancamento               | Enumeração   | Sim   | 1=Valor nominal, 2=Porcentagem      |
    | 007   | valorLancamento              | Decimal      | Sim   | Valor do lançamento                 |
    """
    
    CODIGO_LAYOUT = "08"
    NOME_LAYOUT = "Importação Captação de Crédito"
    DESCRICAO = "Lançamento de captação de crédito para funcionários"
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                        # 001 - Fixo "08"
        "codigoRede",                    # 002 - Obrigatório
        "identificacaoConveniada",       # 003 - Obrigatório
        "identificadorChaveFuncionario", # 004 - Obrigatório
        "valorChaveFuncionario",         # 005 - Obrigatório
        "tipoLancamento",                # 006 - Obrigatório
        "valorLancamento",               # 007 - Obrigatório
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Todas as colunas são obrigatórias neste layout (exceto layout fixo)."""
        return [
            "codigoRede",
            "identificacaoConveniada",
            "identificadorChaveFuncionario",
            "valorChaveFuncionario",
            "tipoLancamento",
            "valorLancamento",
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
        
        # Valor chave funcionário - CPF ou matrícula
        if campo == "valorChaveFuncionario":
            valor_str = str(valor) if valor else ""
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor_str)
            if valor_limpo and valor_limpo.isdigit():
                return Formatadores.formatar_cpf(valor_limpo)
            return valor_str
        
        # Tipo de lançamento - 1=Valor nominal, 2=Porcentagem
        if campo == "tipoLancamento":
            valor_str = str(valor).strip() if valor else ""
            if valor_str in ["1", "2"]:
                return valor_str
            # Mapeia texto
            mapa = {
                "NOMINAL": "1", "VALOR": "1", "V": "1",
                "PORCENTAGEM": "2", "PERCENT": "2", "P": "2", "%": "2",
            }
            return mapa.get(valor_str.upper(), valor_str[:1] if valor_str else "")
        
        # Valor lançamento - decimal
        if campo == "valorLancamento":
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
