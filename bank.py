import random

OPCOES_START = (
    "1. Login",
    "2. Adicionar conta",
    "3. Remover conta",
    "4. Listar contas",
    "5. Carregar ficheiro",
    "6. Gravar ficheiro",
    "0. Sair",
)

OPCOES_USER = (
    "1. Ver saldo",
    "2. Transferir dinheiro",
    "3. Emprego",
    "0. Sair"
)

OPCOES_EMPREGO = (
    "1. Trabalhar",
    "2. Encontrar emprego",
    "3. Despedir-se",
    "0. Sair",
)

class Emprego:
    lista_emprego = {
        1: ("Desempregado", 0),
        2: ("Cashier", 19),
        3: ("Discord Mod", 29),
        4: ("Doctor", 59),
        5: ("Scientist", 99),
        6: ("Streamer", 199),
        7: ("Investor", 599),
        8: ("CEO", 99999),
    }

class User:
    def __init__(self, nome, password, emprego=1, saldo=0.00):
        self.__nome = nome
        self.__password = password
        self.__emprego = emprego
        self.__saldo = saldo

    def __str__(self):
        return f"{self.__nome}: {Emprego.lista_emprego[self.__emprego][0]}"

    def __eq__(self, other):
        if not isinstance(other, User):
            return False
        return self.__nome  == other.__nome

    @property
    def nome(self):
        return self.__nome

    @property
    def password(self):
        return self.__password

    @property
    def emprego(self):
        return self.__emprego

    @property
    def saldo(self):
        return self.__saldo

    def mudar_saldo(self, montante):
        if not isinstance(montante, float):
            raise ValueError("Montante inválido.")
        self.__saldo += montante

    def transf_dinheiro(self, computer, destinatario, montante):
        montante = float(montante)
        if montante > self.saldo:
            raise ValueError("Saldo insuficiente.")
        destinatario = computer.obter_conta(destinatario)
        if self == destinatario:
            raise ValueError("Não pode dar dinheiro a si mesmo.")
        self.mudar_saldo(-montante)
        destinatario.mudar_saldo(montante)

    def trabalhar(self):
        if self.emprego == 1:
            raise ValueError("Não tem emprego")
        self.__saldo += Emprego.lista_emprego[self.emprego][1]

    def atribuir_emprego(self):
        self.__emprego = random.choice([job for job in Emprego.lista_emprego if job != 1])
        return Emprego.lista_emprego[self.__emprego]

    def despedir(self):
        self.__emprego = 1

class Computer:
    def __init__(self, ficheiro=None):
        self.__user_lst = []
        if ficheiro is not None:
            self.carregar_users(ficheiro)

    @property
    def users(self):
        return tuple(self.__user_lst)

    def obter_conta(self, nome):
        for conta in self.users:
            if conta.nome == nome:
                return conta
        raise ValueError("Não existe nenhuma conta com esse nome.")

    def adicionar(self, nome, password):
        if "," in nome:
            raise ValueError("Nome inválido (Não pode conter vírgulas).")
        elif nome == "":
            raise ValueError("Nome inválido (Não pode estar vazio).")
        for conta in self.users:
            if nome == conta.nome:
                raise ValueError("Já existe uma conta com esse nome.")
        novo = User(nome, password)
        self.__user_lst.append(novo)

    def remover(self, conta):
        self.__user_lst.remove(conta)

    def carregar_users(self, ficheiro):
        novos = []
        nomes = []
        for pessoa in self.users:
            nomes.append(pessoa.nome)
        f = open(ficheiro, "r")
        try:
            for linha in f:
                linha = linha.strip().split(",")
                if linha == [""]:
                    continue
                if len(linha) != 4:
                    raise ValueError("Ficheiro de usuários inválido.")
                nome, password, emprego, saldo = linha
                if nome in nomes:
                    raise ValueError("Ficheiro de usuários inválido.")
                emprego = int(emprego)
                if Emprego.lista_emprego.get(emprego) is None:
                    raise ValueError("Ficheiro de usuários inválido.")
                saldo = float(saldo)
                if saldo < 0:
                    raise ValueError("Ficheiro de usuários inválido.")
                pessoa = User(nome, password, emprego, saldo)
                novos.append(pessoa)
        finally:
            f.close()
        for pessoa in novos:
            self.__user_lst.append(pessoa)

    def gravar_users(self, ficheiro):
        f = open(ficheiro, "w")
        for conta in self.users:
            f.write(f"{conta.nome},{conta.password},{conta.emprego},{conta.saldo}\n")
        f.close()

    def login(self, nome, password):
        chave = None
        for conta in self.users:
            if nome == conta.nome:
                chave = conta
        if chave is None:
            raise ValueError("Não existe ninguém com esse nome")
        if password != chave.password:
            raise ValueError("Password errada.")
        return chave

# -/-/- MENUS -/-/-

def check(opcoes, extra=False):
    if extra:
        print(extra)
    for mss in opcoes:
        print(mss)
    while True:
        escolha = input("> ")
        try:
            escolha = int(escolha)
        except ValueError:
            print("Opção inválida.")
        else:
            if 0 <= escolha < len(opcoes):
                return escolha
            print("Opção inválida.")

def menu_inicial():
    pc = Computer()
    while True:
        match check(OPCOES_START):
            case 1:
                # Menu login
                menu_conta(pc)
            case 2:
                # Adicionar conta
                    nome = input("Nome: ")
                    password = input("Password: ")
                    try:
                        pc.adicionar(nome, password)
                    except ValueError as e:
                        print(e)
            case 3:
                # Remover conta
                nome = input("Nome: ")
                try:
                    user = pc.obter_conta(nome)
                except ValueError as e:
                    print(e)
                password = input("Password: ")
                if password != user.password:
                    print("Password errada!")
                else:
                    pc.remover(user)
            case 4:
                # Listar contas
                for conta in pc.users:
                    print(conta)
            case 5:
                # Carregar ficheiro
                ficheiro = input("Ficheiro: ")
                try:
                    pc.carregar_users(ficheiro)
                except FileNotFoundError:
                    print("Ficheiro não existe.")
                except ValueError as e:
                    print(e)
            case 6:
                # Gravar ficheiro
                ficheiro = input("Ficheiro: ")
                try:
                    pc.gravar_users(ficheiro)
                except ValueError as e:
                    print(e)
            case 0:
                # Sair
                break

def menu_conta(computer):
    while True:
        nome = input("Digite o nome: ")
        password = input("Digite a password: ")
        try:
            computer.login(nome, password)
        except ValueError as e:
            print(e)
            return
        else:
            user = computer.obter_conta(nome)
            while True:
                match check(OPCOES_USER, user):
                    case 1:
                        # Ver saldo
                        print(f"Saldo: {user.saldo}€")
                        pass
                    case 2:
                        # Transferir dinheiro
                        destinatario = input("Nome do destinatário: ")
                        montante = input("Montante: ")
                        try:
                            user.transf_dinheiro(computer, destinatario, montante)
                        except ValueError as e:
                            print(e)
                    case 3:
                        # Trabalho
                        menu_emprego(user)
                    case 0:
                        # Voltar
                        return

def menu_emprego(conta):
    while True:
        match check(OPCOES_EMPREGO):
            case 1:
                # Trabalhar
                try:
                    conta.trabalhar()
                except ValueError as e:
                    print(e)
            case 2:
                # Encontrar emprego
                if conta.emprego != 1:
                    print("Já tem um emprego.")
                else:
                    conta.atribuir_emprego()
                    job = Emprego.lista_emprego[conta.emprego][0]
                    pay = Emprego.lista_emprego[conta.emprego][1]
                    print(f"Novo emprego: {job}! Salário: {pay}")
            case 3:
                # Despedir-se
                if conta.emprego == 1:
                    print("Já não tem emprego.")
                else:
                    conta.despedir()
                    print("Está desempregado agora.")
            case 0:
                # Voltar
                return

if __name__ == "__main__":
    menu_inicial()