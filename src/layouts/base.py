"""
Classe base abstrata para todos os layouts.
Define a interface que cada layout deve implementar.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple
import pandas as pd


class LayoutBase(ABC):
    """
    Classe abstrata que define a interface para todos os layouts.
    Cada layout específico deve herdar desta classe e implementar
    o método processar().
    """
    
    # Código do layout (deve ser sobrescrito nas subclasses)
    CODIGO_LAYOUT: str = "00"
    NOME_LAYOUT: str = "Layout Base"
    DESCRICAO: str = "Descrição do layout"
    
    # Delimitador padrão para arquivos TXT
    DELIMITADOR: str = "|"
    
    def __init__(self, dados: pd.DataFrame):
        """
        Inicializa o layout com os dados a serem processados.
        
        Args:
            dados: DataFrame do Pandas com os dados de entrada
        """
        self.dados = dados
        self.erros = []  # Lista para armazenar erros detalhados
        self.avisos = []  # Lista para armazenar avisos
        self._validar_colunas()
    
    @property
    @abstractmethod
    def colunas_obrigatorias(self) -> List[str]:
        """
        Retorna lista de colunas obrigatórias para este layout.
        Deve ser implementado por cada layout específico.
        """
        pass
    
    def _validar_colunas(self) -> None:
        """
        Valida se todas as colunas obrigatórias estão presentes no DataFrame.
        
        Raises:
            ValueError: Se alguma coluna obrigatória estiver ausente
        """
        colunas_df = [col.strip().lower() for col in self.dados.columns]
        
        colunas_faltantes = []
        for coluna in self.colunas_obrigatorias:
            if coluna.lower() not in colunas_df:
                colunas_faltantes.append(coluna)
        
        if colunas_faltantes:
            raise ValueError(
                f"Colunas obrigatórias ausentes no arquivo: {', '.join(colunas_faltantes)}. "
                f"Colunas encontradas: {', '.join(self.dados.columns)}"
            )
    
    def validar_dados(self) -> Tuple[bool, List[str], List[str]]:
        """
        Valida linha por linha verificando campos obrigatórios.
        
        Returns:
            Tupla (sucesso, lista_erros, lista_avisos)
        """
        self.erros = []
        self.avisos = []
        
        for idx, row in self.dados.iterrows():
            numero_linha = idx + 2  # +2 porque linha 1 é cabeçalho e índice começa em 0
            
            # Valida campos obrigatórios
            for campo_obrigatorio in self.colunas_obrigatorias:
                valor = self._obter_valor(row, campo_obrigatorio, None)
                
                if valor is None or valor == "" or (isinstance(valor, str) and valor.strip() == ""):
                    self.erros.append(
                        f"Linha {numero_linha}: Campo obrigatório '{campo_obrigatorio}' está vazio ou nulo"
                    )
            
            # Validações adicionais específicas (pode ser sobrescrito)
            self._validar_linha(row, numero_linha)
        
        return (len(self.erros) == 0, self.erros, self.avisos)
    
    def _validar_linha(self, row: pd.Series, numero_linha: int) -> None:
        """
        Validações adicionais específicas do layout.
        Pode ser sobrescrito pelas subclasses.
        
        Args:
            row: Linha do DataFrame
            numero_linha: Número da linha para referência
        """
        pass
    
    def _normalizar_colunas(self) -> None:
        """Normaliza os nomes das colunas removendo espaços extras."""
        self.dados.columns = [col.strip() for col in self.dados.columns]
    
    def _obter_valor(self, row: pd.Series, coluna: str, default: Any = "") -> Any:
        """
        Obtém valor de uma coluna de forma segura, ignorando case.
        
        Args:
            row: Linha do DataFrame
            coluna: Nome da coluna
            default: Valor padrão se não encontrar
            
        Returns:
            Valor da coluna ou default
        """
        # Tenta encontrar a coluna ignorando case
        for col in row.index:
            if col.strip().lower() == coluna.lower():
                valor = row[col]
                # Trata NaN
                if pd.isna(valor):
                    return default
                return valor
        return default
    
    @abstractmethod
    def processar(self) -> str:
        """
        Processa os dados e retorna o conteúdo formatado.
        
        Returns:
            String com o conteúdo formatado para o arquivo de saída
        """
        pass
    
    def processar_para_json(self) -> List[Dict[str, str]]:
        """
        Processa os dados e retorna como lista de dicionários para JSON.
        Pode ser sobrescrito para customizações específicas.
        
        Returns:
            Lista de dicionários representando cada linha
        """
        # Implementação padrão converte cada linha para dict com valores string
        resultado = []
        for _, row in self.dados.iterrows():
            linha_dict = {}
            for coluna in row.index:
                valor = row[coluna]
                if pd.isna(valor):
                    linha_dict[coluna] = ""
                else:
                    linha_dict[coluna] = str(valor)
            resultado.append(linha_dict)
        return resultado
    
    def get_nome(self) -> str:
        """Retorna o nome do layout."""
        return self.NOME_LAYOUT
    
    def get_codigo(self) -> str:
        """Retorna o código do layout."""
        return self.CODIGO_LAYOUT
    
    def get_descricao(self) -> str:
        """Retorna a descrição do layout."""
        return self.DESCRICAO
    
    def contar_registros(self) -> int:
        """Retorna a quantidade de registros no DataFrame."""
        return len(self.dados)
    
    def get_erros(self) -> List[str]:
        """Retorna lista de erros encontrados."""
        return self.erros
    
    def get_avisos(self) -> List[str]:
        """Retorna lista de avisos."""
        return self.avisos
    
    def __str__(self) -> str:
        return f"{self.CODIGO_LAYOUT} - {self.NOME_LAYOUT}"
    
    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(registros={self.contar_registros()})>"
