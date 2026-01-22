"""
Serviço de escrita de arquivos (TXT e JSON).
"""

import os
import json
from typing import List, Dict, Any


class FileWriter:
    """
    Classe para escrita de arquivos de saída (TXT e JSON).
    """
    
    @staticmethod
    def escrever_txt(conteudo: str, caminho: str, encoding: str = 'utf-8') -> dict:
        """
        Escreve conteúdo em arquivo TXT.
        
        Args:
            conteudo: String com o conteúdo a ser escrito
            caminho: Caminho completo do arquivo de saída
            encoding: Encoding do arquivo (padrão: utf-8)
            
        Returns:
            Dict com informações da operação
        """
        resultado = {
            "sucesso": False,
            "caminho": caminho,
            "linhas": 0,
            "tamanho_bytes": 0,
            "mensagem": ""
        }
        
        try:
            # Garante que o diretório existe
            diretorio = os.path.dirname(caminho)
            if diretorio and not os.path.exists(diretorio):
                os.makedirs(diretorio)
            
            # Escreve o arquivo
            with open(caminho, 'w', encoding=encoding) as arquivo:
                arquivo.write(conteudo)
            
            # Conta linhas e tamanho
            linhas = conteudo.count('\n') + 1 if conteudo else 0
            tamanho = os.path.getsize(caminho)
            
            resultado["sucesso"] = True
            resultado["linhas"] = linhas
            resultado["tamanho_bytes"] = tamanho
            resultado["mensagem"] = f"Arquivo gerado com sucesso: {linhas} linhas, {tamanho} bytes"
            
        except Exception as e:
            resultado["mensagem"] = f"Erro ao escrever arquivo: {str(e)}"
        
        return resultado
    
    @staticmethod
    def escrever_json(dados: List[Dict[str, Any]], caminho: str, encoding: str = 'utf-8', indent: int = 2) -> dict:
        """
        Escreve dados em arquivo JSON (array de objetos).
        
        Args:
            dados: Lista de dicionários a serem escritos
            caminho: Caminho completo do arquivo de saída
            encoding: Encoding do arquivo (padrão: utf-8)
            indent: Indentação do JSON (padrão: 2)
            
        Returns:
            Dict com informações da operação
        """
        resultado = {
            "sucesso": False,
            "caminho": caminho,
            "registros": 0,
            "tamanho_bytes": 0,
            "mensagem": ""
        }
        
        try:
            # Garante que o diretório existe
            diretorio = os.path.dirname(caminho)
            if diretorio and not os.path.exists(diretorio):
                os.makedirs(diretorio)
            
            # Escreve o arquivo JSON
            with open(caminho, 'w', encoding=encoding) as arquivo:
                json.dump(dados, arquivo, ensure_ascii=False, indent=indent)
            
            # Conta registros e tamanho
            registros = len(dados)
            tamanho = os.path.getsize(caminho)
            
            resultado["sucesso"] = True
            resultado["registros"] = registros
            resultado["tamanho_bytes"] = tamanho
            resultado["mensagem"] = f"Arquivo gerado com sucesso: {registros} registros, {tamanho} bytes"
            
        except Exception as e:
            resultado["mensagem"] = f"Erro ao escrever arquivo JSON: {str(e)}"
        
        return resultado
    
    @staticmethod
    def gerar_nome_saida(caminho_entrada: str, sufixo: str = "_saida", extensao: str = ".txt") -> str:
        """
        Gera nome do arquivo de saída baseado no arquivo de entrada.
        
        Args:
            caminho_entrada: Caminho do arquivo de entrada
            sufixo: Sufixo a adicionar antes da extensão
            extensao: Nova extensão do arquivo
            
        Returns:
            Caminho sugerido para o arquivo de saída
            
        Example:
            >>> FileWriter.gerar_nome_saida("C:/dados/funcionarios.xlsx")
            "C:/dados/funcionarios_saida.txt"
        """
        diretorio = os.path.dirname(caminho_entrada)
        nome_base, _ = os.path.splitext(os.path.basename(caminho_entrada))
        
        novo_nome = f"{nome_base}{sufixo}{extensao}"
        
        return os.path.join(diretorio, novo_nome)
    
    @staticmethod
    def verificar_pode_escrever(caminho: str) -> dict:
        """
        Verifica se é possível escrever no caminho especificado.
        
        Args:
            caminho: Caminho do arquivo
            
        Returns:
            Dict com status da verificação
        """
        resultado = {
            "pode_escrever": False,
            "arquivo_existe": False,
            "diretorio_existe": False,
            "mensagem": ""
        }
        
        try:
            diretorio = os.path.dirname(caminho) or "."
            
            # Verifica se o diretório existe
            resultado["diretorio_existe"] = os.path.exists(diretorio)
            
            # Verifica se o arquivo já existe
            resultado["arquivo_existe"] = os.path.exists(caminho)
            
            # Tenta verificar permissão de escrita
            if resultado["diretorio_existe"]:
                # Tenta criar/abrir arquivo temporário
                import tempfile
                try:
                    with tempfile.NamedTemporaryFile(dir=diretorio, delete=True):
                        pass
                    resultado["pode_escrever"] = True
                    resultado["mensagem"] = "OK - Pode escrever no diretório"
                except:
                    resultado["mensagem"] = "Sem permissão de escrita no diretório"
            else:
                # Tenta criar o diretório
                try:
                    os.makedirs(diretorio, exist_ok=True)
                    resultado["pode_escrever"] = True
                    resultado["diretorio_existe"] = True
                    resultado["mensagem"] = "Diretório criado com sucesso"
                except:
                    resultado["mensagem"] = "Não foi possível criar o diretório"
                    
        except Exception as e:
            resultado["mensagem"] = f"Erro ao verificar: {str(e)}"
        
        return resultado
