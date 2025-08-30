from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select
from config import engine, create_db_and_tables
from models import Book
import os

app = FastAPI()

@app.get("/")
def root():
    return {"mensaje": f"Respuesta desde {os.environ.get('HOSTNAME', 'app')}"}

@app.on_event("startup")
def al_iniciar():
    create_db_and_tables()

@app.post("/books/", response_model=Book, status_code=201)
def crear_libro(libro: Book):
    with Session(engine) as sesion:
        sesion.add(libro)
        sesion.commit()
        sesion.refresh(libro)
        return libro

@app.get("/books/", response_model=list[Book])
def obtener_libros():
    with Session(engine) as sesion:
        libros = sesion.exec(select(Book)).all()
        return libros

@app.get("/books/{book_id}", response_model=Book)
def obtener_libro(book_id: int):
    with Session(engine) as sesion:
        libro = sesion.get(Book, book_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Book not found")
        return libro

@app.put("/books/{book_id}", response_model=Book)
def actualizar_libro(book_id: int, libro_actualizado: Book):
    with Session(engine) as sesion:
        libro = sesion.get(Book, book_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Book not found")
        libro.title = libro_actualizado.title
        libro.author = libro_actualizado.author
        libro.category = libro_actualizado.category
        libro.anio = libro_actualizado.anio
        sesion.add(libro)
        sesion.commit()
        sesion.refresh(libro)
        return libro

@app.delete("/books/{book_id}", status_code=204)
def eliminar_libro(book_id: int):
    with Session(engine) as sesion:
        libro = sesion.get(Book, book_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Book not found")
        sesion.delete(libro)
        sesion.commit()
        return

@app.get("/books/filter/", response_model=list[Book])
def filtrar_libros_por_anio(desde_anio: int):
    with Session(engine) as sesion:
        libros = sesion.exec(select(Book).where(Book.anio >= desde_anio)).all()
        return libros
    
@app.get("/books/filter/category/", response_model=list[Book])
def filtrar_libros_por_categoria(categoria: str):
    with Session(engine) as sesion:
        libros = sesion.exec(select(Book).where(Book.category == categoria)).all()
        return libros