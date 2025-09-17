from sqlalchemy.orm import Session
import models
import schemas

def create_cliente(db: Session, cliente: schemas.ClienteCreate):
    db_cliente = models.Cliente(nome=cliente.nome, email=cliente.email)
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

def get_clientes(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Cliente).offset(skip).limit(limit).all()

def get_cliente(db: Session, cliente_id: int):
    return db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()

def delete_cliente(db: Session, cliente_id: int):
    db_cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if db_cliente:
        db.delete(db_cliente)
        db.commit()
    return db_cliente

def create_prato(db: Session, prato: schemas.PratoCreate):
    db_prato = models.Prato(nome=prato.nome, preco=prato.preco)
    db.add(db_prato)
    db.commit()
    db.refresh(db_prato)
    return db_prato

def get_pratos(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Prato).offset(skip).limit(limit).all()

def get_prato(db: Session, prato_id: int):
    return db.query(models.Prato).filter(models.Prato.id == prato_id).first()

def delete_prato(db: Session, prato_id: int):
    db_prato = db.query(models.Prato).filter(models.Prato.id == prato_id).first()
    if db_prato:
        db.delete(db_prato)
        db.commit()
    return db_prato

def create_pedido(db: Session, pedido: schemas.PedidoCreate):
    db_pedido = models.Pedido(cliente_id=pedido.cliente_id)
    db.add(db_pedido)
    db.commit()
    db.refresh(db_pedido)
    
    for item in pedido.itens:
        db_item = models.ItemPedido(
            pedido_id=db_pedido.id,
            prato_id=item.prato_id,
            quantidade=item.quantidade
        )
        db.add(db_item)
    
    db.commit()
    db.refresh(db_pedido)
    return db_pedido

def get_pedidos(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Pedido).offset(skip).limit(limit).all()

def get_pedido(db: Session, pedido_id: int):
    return db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()

def delete_pedido(db: Session, pedido_id: int):
    # Primeiro, exclui todos os itens do pedido
    db.query(models.ItemPedido).filter(models.ItemPedido.pedido_id == pedido_id).delete()
    
    # Depois, exclui o pedido em si
    db_pedido = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if db_pedido:
        db.delete(db_pedido)
        db.commit()
    return db_pedido