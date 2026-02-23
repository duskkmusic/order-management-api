from fastapi import APIRouter, Depends, HTTPException
from dependencies import pegar_sessao
from schemas import PedidoSchema, LoginSchema, ItemPedidoSchema
from sqlalchemy.orm import Session
from models import Pedido, Usuario, ItensPedido
from dependencies import pegar_sessao, verificar_token

order_router = APIRouter(
    prefix="/pedidos",
    tags=["pedidos"],
    dependencies=[Depends(verificar_token)],
)


@order_router.get("/lista")
async def get_orders():
    """Essa e a rota padrao de pedidos do nosso sistema"""
    return {"message": "Pedidos"}


@order_router.post("/pedido")
async def criar_pedido(
    pedido_schema: PedidoSchema,
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token)
):
    novo_pedido = Pedido(usuario=usuario.id)
    session.add(novo_pedido)
    session.commit()
    return {"message": f"Pedido criado. ID: {novo_pedido.id}"}


@order_router.post("/cancelar/{id_pedido}")
async def cancelar_pedido(
    id_pedido: int,
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token)
):
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido nao encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado")

    pedido.status = "cancelado"
    session.commit()
    return {"message": "Pedido cancelado"}


@order_router.get("/listar")
async def listar_pedidos(session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    if not usuario.admin:
        raise HTTPException(status_code=403, detail="Acesso negado")
    else:
        pedidos = session.query(Pedido).all()
        return {"pedidos": pedidos}

@order_router.post("/adicionar-item/{id_pedido}")
async def adicionar_pedido(id_pedido: int,
                            item_pedido_schema: ItemPedidoSchema,
                            session: Session = Depends(pegar_sessao),
                            usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido nao encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado")
    novo_item_pedido = ItensPedido(quantidade=item_pedido_schema.quantidade,
                                 sabor=item_pedido_schema.sabor,
                                 tamanho=item_pedido_schema.tamanho,
                                 preco_unitario=item_pedido_schema.preco_unitario,
                                 pedido=pedido.id)
    session.add(novo_item_pedido)
    session.commit()
    return {"message": "Item adicionado ao pedido"}


@order_router.post("/remover-item/{id_pedido}")
async def remover_pedido(id_pedido: int,
                            session: Session = Depends(pegar_sessao),
                            usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido nao encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado")
    remover_pedido = session.query(ItensPedido).filter(ItensPedido.pedido==pedido.id).delete()
    itens_removidos = remover_pedido
    session.commit()
    return {
    "message": "Itens removidos do pedido",
    "quantidade_removida": itens_removidos
}
