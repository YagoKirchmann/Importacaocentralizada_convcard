"""
Layout 05 - Importação de Funcionários e Lançamento de Créditos
Cadastro de funcionários com lançamento simultâneo de créditos.

Baseado na especificação oficial do sistema Convcard.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout05FuncionarioCredito(LayoutBase):
    """
    Layout para importação de funcionários com lançamento de créditos.
    31 campos conforme especificação oficial Convcard.
    """
    
    CODIGO_LAYOUT = "05"
    NOME_LAYOUT = "Importação Funcionário + Crédito"
    DESCRICAO = "Cadastro de funcionários com lançamento de créditos"
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                     # 001 - Fixo "05"
        "codigoRede",                 # 002 - Obrigatório
        "identificacaoConveniada",    # 003 - Obrigatório
        "identificadorChaveFuncionario", # 004 - Obrigatório
        "valorChaveFuncionario",      # 005 - Obrigatório
        "nomeFuncionario",            # 006 - Obrigatório
        "enderecoFuncionario",        # 007 - Opcional
        "cidadeFuncionario",          # 008 - Opcional
        "bairroFuncionario",          # 009 - Opcional
        "cepFuncionario",             # 010 - Opcional
        "estadoFuncionario",          # 011 - Opcional
        "numeroTelefone",             # 012 - Opcional
        "numeroCelular",              # 013 - Opcional
        "numeroMatricula",            # 014 - Opcional
        "numeroCpf",                  # 015 - Opcional
        "numeroIdentidade",           # 016 - Opcional
        "nomeFuncao",                 # 017 - Opcional
        "nomeSetor",                  # 018 - Opcional
        "sexoFuncionario",            # 019 - Opcional (default M)
        "dataAdmissao",               # 020 - Opcional
        "dataNascimento",             # 021 - Opcional
        "num_crt",                    # 022 - Opcional
        "nomeEmail",                  # 023 - Opcional
        "mesReferencia",              # 024 - Obrigatório
        "anoReferencia",              # 025 - Obrigatório
        "cancelarCreditos",           # 026 - Opcional (default N)
        "valorCredito",               # 027 - Obrigatório
        "dataLiberacao",              # 028 - Opcional
        "codigoBandeiraNoName",       # 029 - Opcional
        "datLiberacaoNoName",         # 030 - Opcional
        "nom_social",                 # 031 - Opcional
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """Colunas obrigatórias conforme especificação."""
        return [
            "codigoRede",
            "identificacaoConveniada",
            "identificadorChaveFuncionario",
            "valorChaveFuncionario",
            "nomeFuncionario",
            "mesReferencia",
            "anoReferencia",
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
        
        # Nome - alfanumérico max 60, maiúsculas
        if campo == "nomeFuncionario":
            return Formatadores.truncar_texto(valor, 60)
        
        # Endereço - alfanumérico max 80, maiúsculas
        if campo == "enderecoFuncionario":
            return Formatadores.truncar_texto(valor, 80)
        
        # Cidade - alfanumérico max 25, maiúsculas
        if campo == "cidadeFuncionario":
            return Formatadores.truncar_texto(valor, 25)
        
        # Bairro - alfanumérico max 25, maiúsculas
        if campo == "bairroFuncionario":
            return Formatadores.truncar_texto(valor, 25)
        
        # CEP - numérico 8 dígitos
        if campo == "cepFuncionario":
            return Formatadores.formatar_cep(valor)
        
        # UF - sigla do estado
        if campo == "estadoFuncionario":
            return Formatadores.formatar_uf(valor)
        
        # Telefone fixo - 10 dígitos (DDD + 8)
        if campo == "numeroTelefone":
            return Formatadores.formatar_telefone_fixo(valor)
        
        # Celular - 11 dígitos (DDD + 9 + 8)
        if campo == "numeroCelular":
            return Formatadores.formatar_telefone(valor)
        
        # Matrícula - alfanumérico max 20
        if campo == "numeroMatricula":
            return str(valor)[:20] if valor else ""
        
        # CPF - 11 dígitos com zeros à esquerda
        if campo == "numeroCpf":
            return Formatadores.formatar_cpf(valor)
        
        # Identidade - numérico max 20
        if campo == "numeroIdentidade":
            return Formatadores.limpar_cpf_cnpj(valor)[:20]
        
        # Função - alfanumérico max 40, maiúsculas
        if campo == "nomeFuncao":
            return Formatadores.truncar_texto(valor, 40)
        
        # Setor - alfanumérico max 40, maiúsculas
        if campo == "nomeSetor":
            return Formatadores.truncar_texto(valor, 40)
        
        # Sexo - M/F (default M)
        if campo == "sexoFuncionario":
            sexo = Formatadores.formatar_sexo(valor)
            return sexo if sexo else "M"
        
        # Datas - formato dd-MM-yyyy
        if campo in ["dataAdmissao", "dataNascimento", "dataLiberacao", "datLiberacaoNoName"]:
            return Formatadores.formatar_data(valor)
        
        # Número do cartão - alfanumérico max 19
        if campo == "num_crt":
            return str(valor)[:19] if valor else ""
        
        # Email - alfanumérico max 50, minúsculas
        if campo == "nomeEmail":
            return str(valor)[:50].lower().strip() if valor else ""
        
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
        
        # Cancelar créditos - S/N (default N)
        if campo == "cancelarCreditos":
            return Formatadores.formatar_flag_sim_nao(valor, "N")
        
        # Valor crédito - decimal
        if campo == "valorCredito":
            return Formatadores.formatar_decimal(valor) if valor else ""
        
        # Código bandeira - inteiro
        if campo == "codigoBandeiraNoName":
            return Formatadores.formatar_inteiro(valor)
        
        # Nome social - alfanumérico max 120, maiúsculas
        if campo == "nom_social":
            return Formatadores.truncar_texto(valor, 120)
        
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
