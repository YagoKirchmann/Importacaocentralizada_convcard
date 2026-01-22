"""
Layout 07 - Manutenção de Funcionário
Atualização cadastral de funcionários no sistema.

Baseado na especificação oficial do sistema Convcard.
Similar ao Layout 01, mas com campo adicional 'chaveParaBusca'.
"""

from typing import List
import pandas as pd

from .base import LayoutBase
from src.utils.formatadores import Formatadores


class Layout07Manutencao(LayoutBase):
    """
    Layout para manutenção/atualização de funcionários.
    42 campos conforme especificação oficial Convcard.
    """
    
    CODIGO_LAYOUT = "07"
    NOME_LAYOUT = "Manutenção de Funcionário"
    DESCRICAO = "Atualização cadastral de funcionários no sistema"
    
    # Lista de todos os campos na ordem correta (conforme especificação)
    CAMPOS = [
        "layout",                     # 001 - Fixo "07"
        "cod_rede",                   # 002 - Obrigatório
        "identificacaoConveniada",    # 003 - Obrigatório
        "cod_seqfunc",                # 004 - Opcional (default 0)
        "identificadorChaveTitular",  # 005 - Obrigatório
        "valorChaveTitular",          # 006 - Obrigatório
        "nom_func",                   # 007 - Obrigatório
        "end_func",                   # 008 - Opcional
        "cid_func",                   # 009 - Opcional
        "bai_func",                   # 010 - Opcional
        "cep_func",                   # 011 - Opcional
        "est_func",                   # 012 - Opcional
        "num_fone",                   # 013 - Opcional
        "num_celular",                # 014 - Condicional
        "num_matricula",              # 015 - Opcional
        "num_cpf",                    # 016 - Obrigatório
        "num_ident",                  # 017 - Opcional
        "num_pis",                    # 018 - Opcional
        "hor_initrab",                # 019 - Opcional
        "hor_fimtrab",                # 020 - Opcional
        "hor_initrav",                # 021 - Opcional
        "hor_fimtrav",                # 022 - Opcional
        "nom_funcao",                 # 023 - Opcional
        "nom_setor",                  # 024 - Opcional
        "num_cartprof",               # 025 - Opcional
        "sex_func",                   # 026 - Opcional (default M)
        "dat_admissao",               # 027 - Opcional
        "dat_nascto",                 # 028 - Obrigatório
        "gra_parentesco",             # 029 - Opcional (default 0)
        "nom_local",                  # 030 - Opcional
        "nom_email",                  # 031 - Condicional
        "flg_comisagenc",             # 032 - Opcional (default N)
        "num_malote",                 # 033 - Opcional
        "num_turno",                  # 034 - Opcional
        "flg_situacao",               # 035 - Opcional
        "vlr_limite",                 # 036 - Opcional
        "chaveParaBusca",             # 037 - Obrigatório (diferencial do Layout 07)
        "num_crt",                    # 038 - Opcional
        "codigo_tipo_cartao",         # 039 - Opcional
        "codigo_bandeira_no_name",    # 040 - Opcional
        "dat_liberacao_no_name",      # 041 - Opcional
        "nom_social",                 # 042 - Opcional
    ]
    
    @property
    def colunas_obrigatorias(self) -> List[str]:
        """
        Colunas obrigatórias - mesmas do Layout 01 + chaveParaBusca
        """
        return [
            "cod_rede",
            "identificacaoConveniada",
            "identificadorChaveTitular",
            "valorChaveTitular",
            "nom_func",
            "num_cpf",
            "dat_nascto",
            "chaveParaBusca",  # Campo adicional obrigatório do Layout 07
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
        if campo == "cod_rede":
            return Formatadores.formatar_codigo_rede(valor)
        
        # Identificação conveniada - CNPJ ou código (max 30)
        if campo == "identificacaoConveniada":
            return Formatadores.formatar_identificacao_conveniada(valor, 30)
        
        # Código sequencial funcionário - 0=Titular, 1=Dependente (default 0)
        if campo == "cod_seqfunc":
            return Formatadores.formatar_codigo_sequencial(valor, "0")
        
        # Identificador chave titular - enumeração 1-5
        if campo == "identificadorChaveTitular":
            return Formatadores.formatar_identificador_chave(valor)
        
        # Valor chave titular - CPF ou matrícula
        if campo == "valorChaveTitular":
            valor_str = str(valor) if valor else ""
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor_str)
            if valor_limpo and valor_limpo.isdigit():
                return Formatadores.formatar_cpf(valor_limpo)
            return valor_str
        
        # Nome - alfanumérico max 60, maiúsculas
        if campo == "nom_func":
            return Formatadores.truncar_texto(valor, 60)
        
        # Endereço - alfanumérico max 80, maiúsculas
        if campo == "end_func":
            return Formatadores.truncar_texto(valor, 80)
        
        # Cidade - alfanumérico max 25, maiúsculas
        if campo == "cid_func":
            return Formatadores.truncar_texto(valor, 25)
        
        # Bairro - alfanumérico max 25, maiúsculas
        if campo == "bai_func":
            return Formatadores.truncar_texto(valor, 25)
        
        # CEP - numérico 8 dígitos
        if campo == "cep_func":
            return Formatadores.formatar_cep(valor)
        
        # UF - sigla do estado
        if campo == "est_func":
            return Formatadores.formatar_uf(valor)
        
        # Telefone fixo - 10 dígitos (DDD + 8)
        if campo == "num_fone":
            return Formatadores.formatar_telefone_fixo(valor)
        
        # Celular - 11 dígitos (DDD + 9 + 8)
        if campo == "num_celular":
            return Formatadores.formatar_telefone(valor)
        
        # Matrícula - alfanumérico max 20
        if campo == "num_matricula":
            return str(valor)[:20] if valor else ""
        
        # CPF - 11 dígitos com zeros à esquerda
        if campo == "num_cpf":
            return Formatadores.formatar_cpf(valor)
        
        # Identidade - numérico max 20
        if campo == "num_ident":
            return Formatadores.limpar_cpf_cnpj(valor)[:20]
        
        # PIS - 11 dígitos com zeros à esquerda
        if campo == "num_pis":
            valor_limpo = Formatadores.limpar_cpf_cnpj(valor)
            return valor_limpo.zfill(11)[:11] if valor_limpo else ""
        
        # Horários - formato HH:mm:ss
        if campo in ["hor_initrab", "hor_fimtrab", "hor_initrav", "hor_fimtrav"]:
            return Formatadores.formatar_hora(valor)
        
        # Função - alfanumérico max 40, maiúsculas
        if campo == "nom_funcao":
            return Formatadores.truncar_texto(valor, 40)
        
        # Setor - alfanumérico max 40, maiúsculas
        if campo == "nom_setor":
            return Formatadores.truncar_texto(valor, 40)
        
        # Carteira profissional - numérico max 16
        if campo == "num_cartprof":
            return Formatadores.limpar_cpf_cnpj(valor)[:16]
        
        # Sexo - M/F (default M)
        if campo == "sex_func":
            sexo = Formatadores.formatar_sexo(valor)
            return sexo if sexo else "M"
        
        # Datas - formato dd-MM-yyyy
        if campo in ["dat_admissao", "dat_nascto", "dat_liberacao_no_name"]:
            return Formatadores.formatar_data(valor)
        
        # Grau de parentesco - 0-10 (default 0)
        if campo == "gra_parentesco":
            return Formatadores.formatar_grau_parentesco(valor, "0")
        
        # Local - alfanumérico max 100, maiúsculas
        if campo == "nom_local":
            return Formatadores.truncar_texto(valor, 100)
        
        # Email - alfanumérico max 50, minúsculas
        if campo == "nom_email":
            return str(valor)[:50].lower().strip() if valor else ""
        
        # Comissão agenciada - S/N (default N)
        if campo == "flg_comisagenc":
            return Formatadores.formatar_flag_sim_nao(valor, "N")
        
        # Malote e turno - inteiro
        if campo in ["num_malote", "num_turno"]:
            return Formatadores.formatar_inteiro(valor)
        
        # Situação - 000/004
        if campo == "flg_situacao":
            return Formatadores.formatar_situacao(valor)
        
        # Valor limite - decimal
        if campo == "vlr_limite":
            return Formatadores.formatar_decimal(valor) if valor else ""
        
        # Chave para busca - enumeração 1-5 (campo específico do Layout 07)
        if campo == "chaveParaBusca":
            return Formatadores.formatar_identificador_chave(valor)
        
        # Número do cartão - alfanumérico max 19
        if campo == "num_crt":
            return str(valor)[:19] if valor else ""
        
        # Códigos inteiros
        if campo in ["codigo_tipo_cartao", "codigo_bandeira_no_name"]:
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
