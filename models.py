from sqlalchemy import create_engine, event, Column, Integer, String, DateTime, ForeignKey, Float, Date
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite://encomendas.db")
Base = declarative_base()

@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor() 
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

class Cliente(Base):
    __tablename__ = "cliente"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String(75), nullable=False)
    email = Column("email", String(100), unique=True)
    telemovel = Column("telemovel", String, nullable=False)

    def __init__(self, nome, email, telemovel):
        self.nome = nome
        self.email = email
        self.telemovel = telemovel

    def __str__(self):
        return f"{self.nome} ({self.email}) - Contacto: {self.telemovel}"


class Produto(Base):
    __tablename__ = "produtos"
    cliente = Column("cliente", ForeignKey("clientes.id"))
    
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    stock = Column("stock", Integer, default=100)
    produto = Column("produto", String, nullable=False)
    descricao = Column("descricao", String(200))
    preco = Column("preco", Float(precision=2))

    def __init__(self, produto, descricao, preco, stock=100):
        self.stock = stock
        self.produto = produto
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return f"{self.produto} (Stock: ({self.stock})"


class Encomenda(Base):
    __tablename__ = "Encomenda"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    cliente = Column("cliente", ForeignKey("clientes.id"))
    data = Column("data",Date)
    estado = Column("estado",String(15),default="pendente")

    def __init__(self,cliente,data,estado="pendente"):
        self.cliente_id = cliente
        self.data = data
        self.estado

    def __str__(self):
        return f"{self.cliente_id} ({self.data}) {self.estado}"

class LinhaEncomenda(Base):
    __tablename__ = "linha_encomenda"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    encomenda_id = Column("encomenda_id",ForeignKey("encomenda.id"))
    Produto = Column("produto",ForeignKey("produtos.id"))
    preco_unit = Column("preco_unit",Float(precision=2),nullable=False)
    qtde = Column("qtde",Integer)

    def __init__(self,cliente_id,data,estado="pending"):
        self.cliente_id = cliente_id
        self.data = data
        self.estado = estado

    def __str__(self):
        return f"{self.cliente_id} ({self.data}) {self.estado}"


    # def save_task(self):
    #     Session.add(self)
    #     Session.commit()

    # def delete_task(self):
    #     Session.delete(self)
    #     Session.commit()

    # def update_task(self,task_up,duration_up,start_date_up,user_up,state_up):
    #     self.task = task_up
    #     self.duration = duration_up
    #     self.start_date = start_date_up
    #     self.user = user_up
    #     self.state = state_up