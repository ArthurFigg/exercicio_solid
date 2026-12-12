# Exercício de princípios SOLID em Python

Exercício didático de orientação a objetos em Python que simula o processamento de pedidos de um e-commerce. O programa combina um carrinho de compras, regras de desconto e diferentes formas de pagamento para demonstrar separação de responsabilidades e uso de abstrações.

> **Escopo:** demonstração local, executada no terminal. Os pagamentos por cartão e PIX são simulados por mensagens impressas; não há integração com serviços financeiros, banco de dados ou interface web.

## Funcionalidades

- Criar itens com nome e preço e adicioná-los a um carrinho.
- Somar os preços dos itens.
- Aplicar múltiplas regras de desconto: valor fixo e percentual.
- Aplicar desconto percentual somente quando o total do carrinho for maior que R$ 100.
- Impedir que o valor final fique negativo.
- Simular pagamentos por cartão e PIX.
- Demonstrar uma operação de estorno para cartão, definida na classe, mas não utilizada nos cenários executados.
- Avisar quando se tenta processar um carrinho vazio.

## Tecnologias

- Python 3
- Biblioteca padrão `abc` para classes abstratas

O arquivo analisado não importa bibliotecas externas.

## Como executar

Clone o repositório e, na pasta raiz, execute:

```bash
python solid/e_commerce.py
```

O script cria um teclado de R$ 150,00 e um mouse de R$ 75,50, aplica desconto de 10% (pois o total ultrapassa R$ 100) e desconto fixo de R$ 20,00 e simula o processamento com cartão e com PIX. Para esses valores, o total bruto é R$ 225,50, o desconto combinado é R$ 42,55 e o valor final é R$ 182,95. Esses valores foram calculados a partir do código; a execução não foi testada nesta revisão.

## Estrutura

```text
solid/
└── e_commerce.py  # Classes, regras de desconto, pagamentos e cenários de exemplo
```

## Conceitos praticados

**Responsabilidade única:** `CarrinhoDeCompras` gerencia itens e total; classes de desconto calculam descontos; classes de pagamento representam meios de pagamento; `ProcessadorDePedidos` coordena o pedido.

**Aberto/fechado:** novas regras podem implementar `RegraDeDesconto`, e novos meios de pagamento podem implementar `Pagavel`, sem exigir mudanças nas classes existentes desses contratos.

**Segregação de interfaces:** `Pagavel` e `Estornavel` são abstrações separadas. `PagamentoPIX` implementa somente pagamento, enquanto `PagamentoCartao` implementa pagamento e estorno.

**Inversão de dependência:** `ProcessadorDePedidos` recebe o processador de pagamento e as regras por injeção no construtor, em vez de criar uma forma de pagamento internamente. O código demonstra essa ideia, embora não faça validação explícita dos tipos recebidos.

## Limitações e possíveis evoluções

- Não existe cobrança ou estorno real; os métodos apenas imprimem mensagens.
- Os descontos são somados sem política de exclusividade ou limites individuais; o total final é limitado a zero.
- Não há validação de preços negativos, percentuais fora de faixa ou itens duplicados.
- Os exemplos são executados diretamente ao importar o arquivo, pois não estão protegidos por `if __name__ == "__main__":`.
- Não foram identificados testes automatizados no commit consultado; não foi executada uma suíte de testes.

## Finalidade

Este repositório é um **estudo prático** de Python, orientação a objetos, abstrações e princípios SOLID. Não representa um sistema de e-commerce pronto para produção.
