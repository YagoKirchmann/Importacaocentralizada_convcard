"""
Layout 02 - Alteração de Situação
Alteração da situação do cartão do funcionário.

Baseado na especificação oficial do sistema Convcard.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout02Situacao(LayoutBase):
    """
    Layout para alteração de situação do cartão.
    6 campos conforme especificação oficial Convcard.
    
    | Ordem | Campo                        | Tipo         | Obrig | Descrição                                    |
    |-------|------------------------------|--------------|-------|----------------------------------------------|
    | 001   | layout                       | Enumeração   | Sim   | Fixo '02'                                    |
    | 002   | codigoRede                   | Inteiro      | Sim   | Código da rede no sistema Convcard           |
    | 003   | identificacaoConveniada      | Alfanum(30)  | Sim   | CNPJ ou código conveniada                    |
    | 004   | identificadorChaveFuncionario| Enumeração   | Sim   | 1=Mat, 2=CPF, 3=RG, 4=Cartão, 5=Cód          |
    | 005   | valorChaveFuncionario        | Alfanumérico | Sim   | Valor da chave do funcionário                |
    | 006   | novaSituacao                 | Enumeração   | Sim   | 000=aprovado, 002-006=bloqueios/cancelado    |
    """
    
    CODIGO_LAYOUT = "02"
    NOME_LAYOUT = "Alteração de Situação"
    DESCRICAO = "Alteração da situação do cartão do funcionário"
    
    # Situações válidas
    SITUACOES_VALIDAS = {
        "000": "aprovado",
        "002": "bloqueio temporário titular",
        "003": "bloqueio temporário dependente",
        "004": "bloqueio temporário titular dependente",
        "005": "cancelado",
        "006": "afastado",
    }
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                        # 001 - Fixo "02"
        "codigoRede",                    # 002 - Obrigatório
        "identificacaoConveniada",       # 003 - Obrigatório
        "identificadorChaveFuncionario", # 004 - Obrigatório
        "valorChaveFuncionario",         # 005 - Obrigatório
        "novaSituacao",                  # 006 - Obrigatório
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Todas as colunas são obrigatórias neste layout."""
        return [
            "codigoRede",
            "identificacaoConveniada",
            "identificadorChaveFuncionario",
            "valorChaveFuncionario",
            "novaSituacao",
        ]
    
    def _formatar_situacao_cartao(self, valor) -> str:
        """
        Formata o código de situação do cartão.
        
        Valores aceitos:
        - 000 = aprovado
        - 002 = bloqueio temporário titular
        - 003 = bloqueio temporário dependente
        - 004 = bloqueio temporário titular dependente
        - 005 = cancelado
        - 006 = afastado
        """
        if valor is None or valor == "":
            return ""
        
        valor_str = str(valor).strip().upper()
        
        # Se já for código válido
        if valor_str in self.SITUACOES_VALIDAS:
            return valor_str
        
        # Tenta converter número
        try:
            codigo = int(float(valor_str))
            codigo_str = str(codigo).zfill(3)
            if codigo_str in self.SITUACOES_VALIDAS:
                return codigo_str
        except:
            pass
        
        # Mapeia texto para código
        mapa_texto = {
            "APROVADO": "000",
            "BLOQUEIO TITULAR": "002",
            "BLOQUEIO DEPENDENTE": "003",
            "BLOQUEIO": "004",
            "CANCELADO": "005",
            "CANCELAR": "005",
            "AFASTADO": "006",
            "AFASTAR": "006",
        }
        
        return mapa_texto.get(valor_str, "")
    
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
        
        # Nova situação - código 000-006
        if campo == "novaSituacao":
            return self._formatar_situacao_cartao(valor)
        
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
