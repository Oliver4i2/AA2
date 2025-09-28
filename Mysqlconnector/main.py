from control import PedidoControl
from models import Pedido, ItemPedido
from db import Database  # supondo que você tenha um módulo db.py com a classe Database

def main():
    db = Database()
    controle = PedidoControl(db)

    print("\n📦 INSERÇÃO")
    pedido = Pedido("Pedro")
    pedido.add_item(ItemPedido("Notebook", 1, 3500.00, "Eletrônicos"))
    controle.salvar_pedido(pedido)

    print("\n✏️ ATUALIZAÇÃO")
    pedido.cliente = "Pedro Silva"
    controle.atualizar_pedido(pedido)

    print("\n📋 LISTAGEM")
    pedidos = controle.listar_pedidos_com_itens()
    for p in pedidos:
        print(f"Pedido ID: {p.id} | Cliente: {p.cliente}")
        for item in p.itens:
            print(f"  - Produto: {item.produto} | Quantidade: {item.quantidade} | Preço: {item.preco} | Categoria: {item.categoria}")

    print("\n🗑️ DELEÇÃO")
    controle.deletar_pedido(pedido.id)

if __name__ == "__main__":
    main()