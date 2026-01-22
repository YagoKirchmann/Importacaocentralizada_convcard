"""
Serviço de leitura de arquivos (Excel e CSV).
"""

import os
from typing import Optional
import pandas as pd


class FileReader:
    """
    Classe para leitura de arquivos Excel (.xlsx, .xls) e CSV.
    Detecta automaticamente o tipo de arquivo pela extensão.
    """
    
    EXTENSOES_EXCEL = ['.xlsx', '.xls']
    EXTENSOES_CSV = ['.csv', '.txt']
    
    @staticmethod
    def ler_arquivo(caminho: str, encoding: str = 'utf-8', separador_csv: str = ',') -> pd.DataFrame:
        """
        Lê arquivo Excel ou CSV e retorna um DataFrame.
        
        Args:
            caminho: Caminho completo do arquivo
            encoding: Encoding para arquivos CSV (padrão: utf-8)
            separador_csv: Separador para arquivos CSV (padrão: vírgula)
            
        Returns:
            DataFrame com os dados do arquivo
            
        Raises:
            FileNotFoundError: Se o arquivo não existir
            ValueError: Se a extensão não for suportada
        """
        if not os.path.exists(caminho):
            raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
        
        _, extensao = os.path.splitext(caminho)
        extensao = extensao.lower()
        
        if extensao in FileReader.EXTENSOES_EXCEL:
            return FileReader._ler_excel(caminho)
        elif extensao in FileReader.EXTENSOES_CSV:
            return FileReader._ler_csv(caminho, encoding, separador_csv)
        else:
            raise ValueError(
                f"Extensão '{extensao}' não suportada. "
                f"Extensões aceitas: {FileReader.EXTENSOES_EXCEL + FileReader.EXTENSOES_CSV}"
            )
    
    @staticmethod
    def _ler_excel(caminho: str, sheet_name: Optional[str] = None) -> pd.DataFrame:
        """
        Lê arquivo Excel.
        
        Args:
            caminho: Caminho do arquivo
            sheet_name: Nome da aba (opcional, usa a primeira por padrão)
            
        Returns:
            DataFrame com os dados
        """
        if sheet_name:
            df = pd.read_excel(caminho, sheet_name=sheet_name)
        else:
            df = pd.read_excel(caminho)
        
        # Normaliza nomes das colunas (remove espaços extras)
        df.columns = [str(col).strip() for col in df.columns]
        
        return df
    
    @staticmethod
    def _ler_csv(caminho: str, encoding: str = 'utf-8', separador: str = ',') -> pd.DataFrame:
        """
        Lê arquivo CSV com tentativa de múltiplos encodings.
        
        Args:
            caminho: Caminho do arquivo
            encoding: Encoding preferido
            separador: Separador de campos
            
        Returns:
            DataFrame com os dados
        """
        encodings_tentar = [encoding, 'utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        separadores_tentar = [separador, ';', ',', '\t', '|']
        
        ultimo_erro = None
        
        for enc in encodings_tentar:
            for sep in separadores_tentar:
                try:
                    df = pd.read_csv(caminho, encoding=enc, sep=sep)
                    
                    # Se só tem uma coluna, provavelmente o separador está errado
                    if len(df.columns) == 1 and sep != separadores_tentar[-1]:
                        continue
                    
                    # Normaliza nomes das colunas
                    df.columns = [str(col).strip() for col in df.columns]
                    
                    return df
                    
                except Exception as e:
                    ultimo_erro = e
                    continue
        
        raise ValueError(f"Não foi possível ler o arquivo CSV: {ultimo_erro}")
    
    @staticmethod
    def listar_abas_excel(caminho: str) -> list:
        """
        Lista as abas disponíveis em um arquivo Excel.
        
        Args:
            caminho: Caminho do arquivo Excel
            
        Returns:
            Lista com nomes das abas
        """
        xl = pd.ExcelFile(caminho)
        return xl.sheet_names
    
    @staticmethod
    def detectar_extensao(caminho: str) -> str:
        """
        Detecta e retorna a extensão do arquivo.
        
        Args:
            caminho: Caminho do arquivo
            
        Returns:
            Extensão em minúsculas (ex: '.xlsx')
        """
        _, extensao = os.path.splitext(caminho)
        return extensao.lower()
    
    @staticmethod
    def validar_arquivo(caminho: str) -> dict:
        """
        Valida se o arquivo existe e é suportado.
        
        Args:
            caminho: Caminho do arquivo
            
        Returns:
            Dict com status de validação
        """
        resultado = {
            "valido": False,
            "existe": False,
            "extensao_suportada": False,
            "extensao": "",
            "mensagem": ""
        }
        
        if not os.path.exists(caminho):
            resultado["mensagem"] = "Arquivo não encontrado"
            return resultado
        
        resultado["existe"] = True
        
        _, extensao = os.path.splitext(caminho)
        extensao = extensao.lower()
        resultado["extensao"] = extensao
        
        extensoes_suportadas = FileReader.EXTENSOES_EXCEL + FileReader.EXTENSOES_CSV
        
        if extensao not in extensoes_suportadas:
            resultado["mensagem"] = f"Extensão não suportada: {extensao}"
            return resultado
        
        resultado["extensao_suportada"] = True
        resultado["valido"] = True
        resultado["mensagem"] = "Arquivo válido"
        
        return resultado
