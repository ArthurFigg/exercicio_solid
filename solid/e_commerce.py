from abc import ABC, abstractmethod


class Item:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class CarrinhoDeCompras:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):
        self.itens.append(item)

    def calcular_total(self):
        return sum(item.preco for item in self.itens)


class RegraDeDesconto(ABC):
    @abstractmethod
    def calcular_desconto(self, carrinho):
        pass

class RegraDeDescontoFixo(RegraDeDesconto):
    def __init__(self, valor_fixo):
        self.valor_fixo = valor_fixo

    def calcular_desconto(self, carrinho):
        return self.valor_fixo

class RegraDeDescontoPercentual(RegraDeDesconto):
    def __init__(self, percentual):
        self.percentual = percentual

    def calcular_desconto(self, carrinho):
        total = carrinho.calcular_total()
        if total > 100:
            return total * (self.percentual / 100)
        return 0


class Pagavel(ABC):
    @abstractmethod
    def pagar(self, valor):
        pass

class Estornavel(ABC):
    @abstractmethod
    def estornar(self, valor):
        pass

class PagamentoCartao(Pagavel, Estornavel):
    def pagar(self, valor):
        print(f"Pagamento de R${valor:.2f} realizado com cartão.")

    def estornar(self, valor):
        print(f"Estorno de R${valor:.2f} realizado no cartão.")

class PagamentoPIX(Pagavel):
    def pagar(self, valor):
        print(f"Pagamento de R${valor:.2f} realizado via PIX.")


class ProcessadorDePedidos:
    def __init__(self, carrinho, lista_de_regras, processador_pagamento):
        self.carrinho = carrinho
        self.lista_de_regras = lista_de_regras
        self.processador_pagamento = processador_pagamento

    def processar_pedido(self):
        if not self.carrinho.itens:
            print("O carrinho está vazio. Adicione itens para processar o pedido.")
            return
        
        print("--- Iniciando processamento do pedido ---")
        
        total_bruto = self.carrinho.calcular_total()
        
        desconto_total = 0
        for regra in self.lista_de_regras:
            desconto_total += regra.calcular_desconto(self.carrinho)
            
        total_final = total_bruto - desconto_total
        total_final = max(0, total_final)

        print(f"Total Bruto: R${total_bruto:.2f}")
        print(f"Total de Descontos: R${desconto_total:.2f}")
        print(f"Valor a Pagar: R${total_final:.2f}")
        
        print("\nIniciando pagamento...")
        self.processador_pagamento.pagar(total_final)
        
        print("\n--- Pedido Finalizado com Sucesso! ---")



item1 = Item("Teclado Gameer", 150.00)
item2 = Item("Mouse Gamer", 75.50)
meu_carrinho = CarrinhoDeCompras()
meu_carrinho.adicionar_item(item1)
meu_carrinho.adicionar_item(item2)

regras_de_hoje = [
    RegraDeDescontoPercentual(10),
    RegraDeDescontoFixo(20)
]


print("="*10, "CENÁRIO COM CARTÃO", "="*10)
pagador_com_cartao = PagamentoCartao()
processador_cartao = ProcessadorDePedidos(meu_carrinho, regras_de_hoje, pagador_com_cartao)
processador_cartao.processar_pedido()

print("\n\n")


print("="*10, "CENÁRIO COM PIX", "="*10)
pagador_com_pix = PagamentoPIX()
processador_pix = ProcessadorDePedidos(meu_carrinho, regras_de_hoje, pagador_com_pix)
processador_pix.processar_pedido()