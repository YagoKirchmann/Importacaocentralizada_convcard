"""
Layout 15 - Importação transferência de crédito
Transferência de crédito entre conveniadas.

Baseado na especificação oficial do sistema Convcard.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout15Transferencia(LayoutBase):
    """
    Layout para importação de transferência de crédito.
    8 campos conforme especificação oficial Convcard.
    
    | Ordem | Campo                                | Tipo         | Obrig | Descrição                                    |
    |-------|--------------------------------------|--------------|-------|----------------------------------------------|
    | 001   | layout                               | Enumeração   | Sim   | Fixo '15'                                    |
    | 002   | codigoRedeOrigem                     | Inteiro      | Sim   | Código da rede origem no sistema Convcard    |
    | 003   | identificacaoConveniadaOrigem        | Alfanum(30)  | Sim   | CNPJ ou código conveniada origem             |
    | 004   | codigoRedeDestino                    | Inteiro      | Sim   | Código da rede destino no sistema Convcard   |
    | 005   | identificacaoConveniadaDestino       | Alfanum(30)  | Sim   | CNPJ ou código conveniada destino            |
    | 006   | identificadorChaveFuncionarioDestino | Enumeração   | Sim   | 1=Mat, 2=CPF, 3=RG, 4=Cartão, 5=Cód          |
    | 007   | valorChaveFuncionarioDestino         | Alfanumérico | Sim   | Valor da chave do funcionário                |
    | 008   | valorTransferencia                   | Decimal      | Sim   | Valor da transferência                       |
    """
    
    CODIGO_LAYOUT = "15"
    NOME_LAYOUT = "Importação transferência de crédito"
    DESCRICAO = "Transferência de crédito entre conveniadas"
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                                # 001 - Fixo "15"
        "codigoRedeOrigem",                      # 002 - Obrigatório
        "identificacaoConveniadaOrigem",         # 003 - Obrigatório
        "codigoRedeDestino",                     # 004 - Obrigatório
        "identificacaoConveniadaDestino",        # 005 - Obrigatório
        "identificadorChaveFuncionarioDestino",  # 006 - Obrigatório
        "valorChaveFuncionarioDestino",          # 007 - Obrigatório
        "valorTransferencia",                    # 008 - Obrigatório
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Todas as colunas são obrigatórias neste layout (exceto 'layout' que é fixo)."""
        return [
            "codigoRedeOrigem",
            "identificacaoConveniadaOrigem",
            "codigoRedeDestino",
            "identificacaoConveniadaDestino",
            "identificadorChaveFuncionarioDestino",
            "valorChaveFuncionarioDestino",
            "valorTransferencia",
        ]
    
    def _formatar_campo(self, row: pd.Series, campo: str) -> str:
        """
        Formata um campo específico usando os formatadores universais.
        """
        valor = self._obter_valor(row, campo, "")
        
        # Campo fixo - layout
        if campo == "layout":
            return self.CODIGO_LAYOUT
        
        # Código da rede origem - inteiro
        if campo == "codigoRedeOrigem":
            return Formatadores.formatar_codigo_rede(valor)
        
        # Identificação conveniada origem - CNPJ ou código (max 30)
        if campo == "identificacaoConveniadaOrigem":
            return Formatadores.formatar_identificacao_conveniada(valor, 30)
        
        # Código da rede destino - inteiro
        if campo == "codigoRedeDestino":
            return Formatadores.formatar_codigo_rede(valor)
        
        # Identificação conveniada destino - CNPJ ou código (max 30)
        if campo == "identificacaoConveniadaDestino":
            return Formatadores.formatar_identificacao_conveniada(valor, 30)
        
        # Identificador chave funcionário destino - enumeração 1-5
        if campo == "identificadorChaveFuncionarioDestino":
            return Formatadores.formatar_identificador_chave(valor)
        
        # Valor chave funcionário destino - CPF ou matrícula
        if campo == "valorChaveFuncionarioDestino":
            valor_str = str(valor) if valor else ""
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor_str)
            if valor_limpo and valor_limpo.isdigit():
                return Formatadores.formatar_cpf(valor_limpo)
            return valor_str
        
        # Valor transferência - decimal
        if campo == "valorTransferencia":
            return Formatadores.formatar_decimal(valor, 2)
        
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
