"""
Módulo de formatadores estáticos para uso em todos os layouts.
Centraliza regras de formatação de CPF, CNPJ, datas, valores monetários, etc.
"""

import re
from datetime import datetime, date
from typing import Union, Optional


class Formatadores:
    """
    Classe estática com métodos de formatação para dados bancários/sistêmicos.
    Todos os métodos são estáticos e podem ser chamados diretamente.
    """
    
    @staticmethod
    def limpar_cpf_cnpj(valor: Union[str, int, float, None]) -> str:
        """
        Remove pontos, traços, barras e espaços de CPF/CNPJ.
        Mantém apenas números.
        
        Args:
            valor: CPF ou CNPJ com ou sem formatação
            
        Returns:
            String contendo apenas números
            
        Examples:
            >>> Formatadores.limpar_cpf_cnpj("123.456.789-00")
            "12345678900"
            >>> Formatadores.limpar_cpf_cnpj("12.345.678/0001-90")
            "12345678000190"
        """
        if valor is None:
            return ""
        
        # Converte para string e remove caracteres não numéricos
        valor_str = str(valor)
        return re.sub(r'\D', '', valor_str)
    
    @staticmethod
    def formatar_cpf(valor: Union[str, int, float, None]) -> str:
        """
        Formata CPF: remove caracteres especiais e preenche com zeros à esquerda
        até completar 11 dígitos.
        
        Args:
            valor: CPF com ou sem formatação
            
        Returns:
            String com 11 dígitos (zeros à esquerda se necessário)
            
        Examples:
            >>> Formatadores.formatar_cpf("123.456.789-00")
            "12345678900"
            >>> Formatadores.formatar_cpf("1234567890")
            "01234567890"
            >>> Formatadores.formatar_cpf(12345678900)
            "12345678900"
        """
        if valor is None:
            return "0" * 11
        
        # Limpa caracteres especiais
        valor_limpo = Formatadores.limpar_cpf_cnpj(valor)
        
        if not valor_limpo:
            return "0" * 11
        
        # Preenche com zeros à esquerda até ter 11 dígitos
        return valor_limpo.zfill(11)
    
    @staticmethod
    def formatar_cnpj(valor: Union[str, int, float, None]) -> str:
        """
        Formata CNPJ: remove caracteres especiais e preenche com zeros à esquerda
        até completar 14 dígitos.
        
        Args:
            valor: CNPJ com ou sem formatação
            
        Returns:
            String com 14 dígitos (zeros à esquerda se necessário)
            
        Examples:
            >>> Formatadores.formatar_cnpj("12.345.678/0001-90")
            "12345678000190"
        """
        if valor is None:
            return "0" * 14
        
        # Limpa caracteres especiais
        valor_limpo = Formatadores.limpar_cpf_cnpj(valor)
        
        if not valor_limpo:
            return "0" * 14
        
        # Preenche com zeros à esquerda até ter 14 dígitos
        return valor_limpo.zfill(14)
    
    @staticmethod
    def formatar_telefone(valor: Union[str, int, float, None], com_nono_digito: bool = True) -> str:
        """
        Formata telefone/celular para o padrão brasileiro.
        Remove caracteres especiais e ajusta para 11 dígitos (DDD + 9 + número).
        
        Args:
            valor: Telefone com ou sem formatação
            com_nono_digito: Se True, adiciona o 9 quando necessário (celular)
            
        Returns:
            String com 11 dígitos (padrão celular brasileiro)
            
        Examples:
            >>> Formatadores.formatar_telefone("(11) 99999-1234")
            "11999991234"
            >>> Formatadores.formatar_telefone("11999991234")
            "11999991234"
            >>> Formatadores.formatar_telefone("1199991234")
            "11999991234"  # Adiciona o 9
            >>> Formatadores.formatar_telefone("999991234")
            "00999991234"  # Preenche DDD com zeros
        """
        if valor is None:
            return ""
        
        # Limpa caracteres especiais, mantém apenas números
        valor_limpo = Formatadores.limpar_cpf_cnpj(valor)
        
        if not valor_limpo:
            return ""
        
        # VALIDAÇÃO: Se começar com três zeros (000), retorna vazio
        if valor_limpo.startswith('000'):
            return ""
        
        # Remove zeros à esquerda que não fazem parte do número
        valor_limpo = valor_limpo.lstrip('0') or '0'
        
        # Se tiver mais de 11 dígitos, pode ser telefone com código do país
        # Remove o 55 do início se existir
        if len(valor_limpo) >= 13 and valor_limpo.startswith('55'):
            valor_limpo = valor_limpo[2:]
        
        # VALIDAÇÃO: Não pode ter mais de 11 dígitos
        if len(valor_limpo) > 11:
            # Pega apenas os últimos 11 dígitos
            valor_limpo = valor_limpo[-11:]
        
        # Agora trata o número
        tamanho = len(valor_limpo)
        
        if tamanho == 11:
            # Já está no formato correto (DDD + 9 + 8 dígitos)
            return valor_limpo
        
        elif tamanho == 10 and com_nono_digito:
            # Falta o nono dígito (DDD + 8 dígitos)
            # Adiciona o 9 após o DDD
            ddd = valor_limpo[:2]
            numero = valor_limpo[2:]
            return f"{ddd}9{numero}"
        
        elif tamanho == 10:
            # Telefone fixo (DDD + 8 dígitos) - não adiciona 9
            return valor_limpo
        
        elif tamanho == 9:
            # Apenas o número com 9 (sem DDD)
            # Preenche DDD com zeros
            return f"00{valor_limpo}"
        
        elif tamanho == 8:
            # Apenas o número sem 9 e sem DDD
            if com_nono_digito:
                return f"009{valor_limpo}"
            return f"00{valor_limpo}"
        
        elif tamanho < 8:
            # Número incompleto - preenche com zeros à esquerda
            return valor_limpo.zfill(11)
        
        else:
            # Número maior que 11 dígitos - retorna os últimos 11
            return valor_limpo[-11:]
    
    @staticmethod
    def formatar_telefone_fixo(valor: Union[str, int, float, None]) -> str:
        """
        Formata telefone fixo para o padrão brasileiro (10 dígitos: DDD + 8 dígitos).
        
        Args:
            valor: Telefone com ou sem formatação
            
        Returns:
            String com 10 dígitos (padrão fixo brasileiro)
            
        Examples:
            >>> Formatadores.formatar_telefone_fixo("(11) 3333-1234")
            "1133331234"
        """
        if valor is None:
            return ""
        
        valor_limpo = Formatadores.limpar_cpf_cnpj(valor)
        
        if not valor_limpo:
            return ""
        
        # VALIDAÇÃO: Se começar com três zeros (000), retorna vazio
        if valor_limpo.startswith('000'):
            return ""
        
        # Remove zeros à esquerda
        valor_limpo = valor_limpo.lstrip('0') or '0'
        
        # VALIDAÇÃO: Não pode ter mais de 11 dígitos (fixo máximo 10, mas aceita 11 para converter)
        if len(valor_limpo) > 11:
            valor_limpo = valor_limpo[-11:]
        
        # Se tiver 11 dígitos e o terceiro for 9, remove o 9 (é celular)
        if len(valor_limpo) == 11 and valor_limpo[2] == '9':
            valor_limpo = valor_limpo[:2] + valor_limpo[3:]
        
        # Preenche ou trunca para 10 dígitos
        if len(valor_limpo) < 10:
            return valor_limpo.zfill(10)
        return valor_limpo[:10]
    
    @staticmethod
    def formatar_data(valor: Union[str, datetime, date, None], formato_saida: str = "%d-%m-%Y") -> str:
        """
        Formata data para o padrão especificado.
        Entrada pode ser datetime, date ou string em diversos formatos.
        Saída padrão: dd-MM-yyyy
        
        Args:
            valor: Data em qualquer formato aceito
            formato_saida: Formato de saída (padrão: dd-MM-yyyy)
            
        Returns:
            String no formato especificado
            
        Examples:
            >>> Formatadores.formatar_data(datetime(2024, 1, 15))
            "15-01-2024"
            >>> Formatadores.formatar_data("2024-01-15")
            "15-01-2024"
        """
        if valor is None or valor == "" or (isinstance(valor, float) and str(valor) == 'nan'):
            return ""
        
        # Se já for datetime ou date
        if isinstance(valor, (datetime, date)):
            return valor.strftime(formato_saida)
        
        # Se for string, tentar parsear
        valor_str = str(valor).strip()
        
        # Lista de formatos comuns para tentar
        formatos_entrada = [
            "%Y-%m-%d",           # 2024-01-15
            "%d/%m/%Y",           # 15/01/2024
            "%d-%m-%Y",           # 15-01-2024
            "%Y/%m/%d",           # 2024/01/15
            "%d.%m.%Y",           # 15.01.2024
            "%Y-%m-%d %H:%M:%S",  # 2024-01-15 10:30:00
            "%d/%m/%Y %H:%M:%S",  # 15/01/2024 10:30:00
        ]
        
        for formato in formatos_entrada:
            try:
                data_parsed = datetime.strptime(valor_str, formato)
                return data_parsed.strftime(formato_saida)
            except ValueError:
                continue
        
        # Se não conseguiu parsear, retorna vazio
        return ""
    
    @staticmethod
    def formatar_hora(valor: Union[str, datetime, None], formato_saida: str = "%H:%M:%S") -> str:
        """
        Formata hora para o padrão HH:mm:ss.
        
        Args:
            valor: Hora em qualquer formato aceito
            formato_saida: Formato de saída (padrão: HH:mm:ss)
            
        Returns:
            String no formato HH:mm:ss
            
        Examples:
            >>> Formatadores.formatar_hora(datetime.now())
            "14:30:45"
        """
        if valor is None or valor == "":
            return ""
        
        if isinstance(valor, datetime):
            return valor.strftime(formato_saida)
        
        valor_str = str(valor).strip()
        
        formatos_entrada = [
            "%H:%M:%S",      # 14:30:45
            "%H:%M",         # 14:30
            "%H%M%S",        # 143045
            "%H%M",          # 1430
        ]
        
        for formato in formatos_entrada:
            try:
                hora_parsed = datetime.strptime(valor_str, formato)
                return hora_parsed.strftime(formato_saida)
            except ValueError:
                continue
        
        return ""
    
    @staticmethod
    def formatar_decimal(valor: Union[str, int, float, None], casas_decimais: int = 2) -> str:
        """
        Formata valor numérico com ponto como separador decimal.
        
        Args:
            valor: Valor numérico
            casas_decimais: Número de casas decimais (padrão: 2)
            
        Returns:
            String com ponto como separador decimal
            
        Examples:
            >>> Formatadores.formatar_decimal(1234.5)
            "1234.50"
            >>> Formatadores.formatar_decimal("1.234,56")
            "1234.56"
        """
        if valor is None or valor == "" or (isinstance(valor, float) and str(valor) == 'nan'):
            return "0." + "0" * casas_decimais
        
        # Se for string, limpar formatação brasileira
        if isinstance(valor, str):
            # Remove pontos de milhar e substitui vírgula por ponto
            valor_limpo = valor.replace(".", "").replace(",", ".")
            # Remove símbolos monetários
            valor_limpo = re.sub(r'[R$\s]', '', valor_limpo)
            try:
                valor = float(valor_limpo)
            except ValueError:
                return "0." + "0" * casas_decimais
        
        return f"{float(valor):.{casas_decimais}f}"
    
    @staticmethod
    def truncar_texto(texto: Union[str, None], tamanho_maximo: int, maiusculas: bool = True) -> str:
        """
        Corta texto se ultrapassar tamanho limite e converte para maiúsculas.
        
        Args:
            texto: Texto a ser processado
            tamanho_maximo: Tamanho máximo permitido
            maiusculas: Se True, converte para maiúsculas (padrão: True)
            
        Returns:
            Texto truncado e em maiúsculas
            
        Examples:
            >>> Formatadores.truncar_texto("João da Silva", 10)
            "JOÃO DA SI"
        """
        if texto is None or (isinstance(texto, float) and str(texto) == 'nan'):
            return ""
        
        texto_str = str(texto).strip()
        
        if maiusculas:
            texto_str = texto_str.upper()
        
        return texto_str[:tamanho_maximo]
    
    @staticmethod
    def formatar_valor_monetario(valor: Union[str, int, float, None], casas_decimais: int = 2) -> str:
        """
        Formata valor monetário removendo símbolos e usando ponto como separador.
        
        Args:
            valor: Valor monetário
            casas_decimais: Casas decimais (padrão: 2)
            
        Returns:
            String formatada sem símbolos monetários
            
        Examples:
            >>> Formatadores.formatar_valor_monetario("R$ 1.234,56")
            "1234.56"
        """
        return Formatadores.formatar_decimal(valor, casas_decimais)
    
    @staticmethod
    def formatar_mes_ano(valor: Union[str, datetime, date, None], formato_saida: str = "%m/%Y") -> str:
        """
        Formata mês/ano para o padrão MM/AAAA.
        
        Args:
            valor: Data ou string com mês/ano
            formato_saida: Formato de saída (padrão: MM/AAAA)
            
        Returns:
            String no formato especificado
            
        Examples:
            >>> Formatadores.formatar_mes_ano(datetime(2024, 1, 15))
            "01/2024"
        """
        if valor is None or valor == "":
            return ""
        
        if isinstance(valor, (datetime, date)):
            return valor.strftime(formato_saida)
        
        valor_str = str(valor).strip()
        
        # Tentar parsear formatos comuns
        formatos_entrada = [
            "%m/%Y",       # 01/2024
            "%m-%Y",       # 01-2024
            "%Y-%m",       # 2024-01
            "%Y/%m",       # 2024/01
            "%m%Y",        # 012024
            "%Y-%m-%d",    # 2024-01-15
            "%d/%m/%Y",    # 15/01/2024
        ]
        
        for formato in formatos_entrada:
            try:
                data_parsed = datetime.strptime(valor_str, formato)
                return data_parsed.strftime(formato_saida)
            except ValueError:
                continue
        
        return ""
    
    @staticmethod
    def formatar_sexo(valor: Union[str, None]) -> str:
        """
        Normaliza campo de sexo para M ou F.
        
        Args:
            valor: Representação do sexo (masculino/feminino, m/f, 1/2, etc)
            
        Returns:
            "M" ou "F"
        """
        if valor is None or valor == "":
            return ""
        
        valor_str = str(valor).strip().upper()
        
        if valor_str in ("M", "MASCULINO", "MASC", "1", "H", "HOMEM"):
            return "M"
        elif valor_str in ("F", "FEMININO", "FEM", "2", "MULHER"):
            return "F"
        
        return valor_str[:1] if valor_str else ""
    
    @staticmethod
    def preencher_zeros_esquerda(valor: Union[str, int, None], tamanho: int) -> str:
        """
        Preenche valor com zeros à esquerda até atingir o tamanho especificado.
        
        Args:
            valor: Valor a ser preenchido
            tamanho: Tamanho final desejado
            
        Returns:
            String com zeros à esquerda
            
        Examples:
            >>> Formatadores.preencher_zeros_esquerda("123", 10)
            "0000000123"
        """
        if valor is None:
            return "0" * tamanho
        
        valor_str = str(valor).strip()
        return valor_str.zfill(tamanho)
    
    @staticmethod
    def preencher_espacos_direita(valor: Union[str, None], tamanho: int) -> str:
        """
        Preenche valor com espaços à direita até atingir o tamanho especificado.
        
        Args:
            valor: Valor a ser preenchido
            tamanho: Tamanho final desejado
            
        Returns:
            String com espaços à direita
        """
        if valor is None:
            return " " * tamanho
        
        valor_str = str(valor).strip()
        return valor_str.ljust(tamanho)
    
    # =========================================================================
    # FORMATADORES ESPECÍFICOS PARA LAYOUTS CONVCARD
    # =========================================================================
    
    # UFs válidos do Brasil
    UFS_BRASIL = [
        "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA",
        "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN",
        "RS", "RO", "RR", "SC", "SP", "SE", "TO"
    ]
    
    @staticmethod
    def formatar_cep(valor: Union[str, int, float, None]) -> str:
        """
        Formata CEP: remove caracteres especiais e preenche com zeros à esquerda
        até completar 8 dígitos.
        
        Args:
            valor: CEP com ou sem formatação
            
        Returns:
            String com 8 dígitos
            
        Examples:
            >>> Formatadores.formatar_cep("01310-100")
            "01310100"
            >>> Formatadores.formatar_cep("1310100")
            "01310100"
        """
        if valor is None:
            return ""
        
        valor_limpo = Formatadores.limpar_cpf_cnpj(valor)
        
        if not valor_limpo:
            return ""
        
        return valor_limpo.zfill(8)[:8]
    
    @staticmethod
    def formatar_uf(valor: Union[str, None]) -> str:
        """
        Formata e valida UF (sigla do estado brasileiro).
        
        Args:
            valor: Sigla do estado
            
        Returns:
            Sigla válida em maiúsculas ou vazio se inválida
            
        Examples:
            >>> Formatadores.formatar_uf("sp")
            "SP"
            >>> Formatadores.formatar_uf("XX")
            ""
        """
        if valor is None or valor == "":
            return ""
        
        valor_str = str(valor).upper().strip()[:2]
        
        return valor_str if valor_str in Formatadores.UFS_BRASIL else ""
    
    @staticmethod
    def formatar_identificador_chave(valor: Union[str, int, None]) -> str:
        """
        Formata identificador de chave do funcionário/titular.
        
        Valores aceitos:
        - 1 = Matrícula
        - 2 = CPF
        - 3 = Identidade/RG
        - 4 = Número do cartão
        - 5 = Código do funcionário
        
        Args:
            valor: Código numérico ou texto descritivo
            
        Returns:
            Código numérico (1-5)
            
        Examples:
            >>> Formatadores.formatar_identificador_chave("CPF")
            "2"
            >>> Formatadores.formatar_identificador_chave(1)
            "1"
        """
        if valor is None or valor == "":
            return ""
        
        valor_str = str(valor).strip()
        
        # Se já for número válido
        if valor_str in ["1", "2", "3", "4", "5"]:
            return valor_str
        
        # Tenta converter float para int
        try:
            valor_int = int(float(valor_str))
            if 1 <= valor_int <= 5:
                return str(valor_int)
        except:
            pass
        
        # Mapeia texto para código
        mapa = {
            "MATRICULA": "1", "MAT": "1", "MATRÍCULA": "1",
            "CPF": "2",
            "RG": "3", "IDENTIDADE": "3", "IDENT": "3",
            "CARTAO": "4", "CARTÃO": "4", "CARD": "4",
            "CODIGO": "5", "CÓDIGO": "5", "COD": "5", "FUNC": "5",
        }
        
        return mapa.get(valor_str.upper(), "")
    
    @staticmethod
    def formatar_flag_sim_nao(valor: Union[str, int, bool, None], default: str = "N") -> str:
        """
        Formata flag booleana para S (Sim) ou N (Não).
        
        Args:
            valor: Valor representando sim/não
            default: Valor padrão se não informado (default: "N")
            
        Returns:
            "S" ou "N"
            
        Examples:
            >>> Formatadores.formatar_flag_sim_nao("sim")
            "S"
            >>> Formatadores.formatar_flag_sim_nao(True)
            "S"
            >>> Formatadores.formatar_flag_sim_nao(None)
            "N"
        """
        if valor is None or valor == "":
            return default
        
        # Boolean
        if isinstance(valor, bool):
            return "S" if valor else "N"
        
        valor_str = str(valor).upper().strip()
        
        if valor_str in ["S", "SIM", "TRUE", "1", "Y", "YES", "V", "VERDADEIRO"]:
            return "S"
        
        return "N"
    
    @staticmethod
    def formatar_codigo_rede(valor: Union[str, int, float, None]) -> str:
        """
        Formata código da rede/administradora.
        
        Args:
            valor: Código numérico
            
        Returns:
            String numérica
            
        Examples:
            >>> Formatadores.formatar_codigo_rede(1)
            "1"
            >>> Formatadores.formatar_codigo_rede("1.0")
            "1"
        """
        if valor is None or valor == "":
            return ""
        
        try:
            return str(int(float(valor)))
        except:
            return str(valor).strip()
    
    @staticmethod
    def formatar_identificacao_conveniada(valor: Union[str, int, None], max_tamanho: int = 30) -> str:
        """
        Formata identificação da conveniada (CNPJ ou código).
        Se for CNPJ, remove formatação. Caso contrário, mantém como está.
        
        Args:
            valor: CNPJ formatado ou código alfanumérico
            max_tamanho: Tamanho máximo (default: 30)
            
        Returns:
            String limpa truncada no tamanho máximo
            
        Examples:
            >>> Formatadores.formatar_identificacao_conveniada("12.345.678/0001-90")
            "12345678000190"
            >>> Formatadores.formatar_identificacao_conveniada("CONV001")
            "CONV001"
        """
        if valor is None or valor == "":
            return ""
        
        valor_str = str(valor).strip()
        
        # Se parecer CNPJ (tem pontos, barras ou traços), limpa
        if any(c in valor_str for c in "./-"):
            return Formatadores.limpar_cpf_cnpj(valor_str)[:max_tamanho]
        
        return valor_str[:max_tamanho]
    
    @staticmethod
    def formatar_codigo_sequencial(valor: Union[str, int, None], default: str = "0") -> str:
        """
        Formata código sequencial do funcionário (titular/dependente).
        
        Valores aceitos:
        - 0 = Titular
        - 1 = Dependente
        
        Args:
            valor: Código (0 ou 1)
            default: Valor padrão (default: "0")
            
        Returns:
            "0" ou "1"
        """
        if valor is None or valor == "":
            return default
        
        valor_str = str(valor).strip()
        
        if valor_str in ["0", "1"]:
            return valor_str
        
        # Mapeia texto
        if valor_str.upper() in ["TITULAR", "TIT", "T"]:
            return "0"
        if valor_str.upper() in ["DEPENDENTE", "DEP", "D"]:
            return "1"
        
        return default
    
    @staticmethod
    def formatar_grau_parentesco(valor: Union[str, int, None], default: str = "0") -> str:
        """
        Formata grau de parentesco (0 a 10).
        
        Valores:
        - 0 = Indefinido
        - 1 = Filho(a)
        - 2 = Esposo(a)
        - 3 = Outros
        - 4 = Enteado(a)
        - 5 = Concubino(a)
        - 6 = Companheiro(a)
        - 7 = Filho(a) Adotivo(a)
        - 8 = Pai/Mãe
        - 9 = Neto(a)
        - 10 = Sogro(a)
        
        Args:
            valor: Código (0 a 10)
            default: Valor padrão (default: "0")
            
        Returns:
            Código numérico válido
        """
        if valor is None or valor == "":
            return default
        
        try:
            codigo = int(float(str(valor).strip()))
            if 0 <= codigo <= 10:
                return str(codigo)
        except:
            pass
        
        return default
    
    @staticmethod
    def formatar_situacao(valor: Union[str, int, None]) -> str:
        """
        Formata código de situação do funcionário.
        
        Valores aceitos:
        - 000 = Aprovado
        - 004 = Bloqueio temporário
        
        Args:
            valor: Código de situação
            
        Returns:
            Código de 3 dígitos ou vazio
        """
        if valor is None or valor == "":
            return ""
        
        valor_str = str(valor).strip()
        
        # Aceita com ou sem zeros
        if valor_str in ["000", "0", "APROVADO"]:
            return "000"
        if valor_str in ["004", "4", "BLOQUEIO", "BLOQUEADO"]:
            return "004"
        
        # Tenta formatar número
        try:
            codigo = int(float(valor_str))
            return str(codigo).zfill(3)
        except:
            pass
        
        return ""
    
    @staticmethod
    def formatar_inteiro(valor: Union[str, int, float, None]) -> str:
        """
        Formata valor para inteiro (remove decimais).
        
        Args:
            valor: Valor numérico
            
        Returns:
            String numérica inteira ou vazio
            
        Examples:
            >>> Formatadores.formatar_inteiro(1.0)
            "1"
            >>> Formatadores.formatar_inteiro("2.5")
            "2"
        """
        if valor is None or valor == "":
            return ""
        
        try:
            return str(int(float(valor)))
        except:
            return ""
