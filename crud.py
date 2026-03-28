from fastapi import FastAPI,status
from fastapi.exceptions import HTTPException 
from pydantic import BaseModel

books=[
    {
        "id":1,
        "title":"The Great Gatsby",
        "author":"F. Scott Fitzgerald",
        "publish_date":"1925-04-10"
    },
    {
        "id":2,
        "title":"To Kill a Mockingbird",
        "author":"Harper Lee",
        "publish_date":"1960-07-11"
    },
    {
        "id":3,
        "title":"1984",
        "author":"George Orwell",
        "publish_date":"1949-06-08"
    },
    {
        "id":4,
        "title":"Pride and Prejudice",
        "author":"Jane Austen",
        "publish_date":"1813-01-28"
    },
    {
        "id":5,
        "title":"The Catcher in the Rye",
        "author":"J. D. Salinger",
        "publish_date":"1951-07-16"
    }
]

app=FastAPI()

@app.get("/books")
def get_books():
    return books

@app.get("/books/{id}")
def get_book(id:int):
    for book in books:
        if book["id"]==id:
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")        
    

class Book(BaseModel):
    id:int
    title:str
    author:str
    publish_date:str

@app.post("/books")
def create_book(book:Book):
    new_book=book.model_dump()
    books.append(new_book)
    return new_book

class BookUpdate(BaseModel):
    title:str
    author:str
    publish_date:str
    
@app.put("/books/{id}")
def update_book(id:int, book_update:BookUpdate):
    for book in books:
        if book["id"]==id:
            book["title"]=book_update.title
            book["author"]=book_update.author
            book["publish_date"]=book_update.publish_date
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")

@app.delete("/books/{id}")
def delete_book(id:int):
    for book in books:
        if book["id"]==id:
            books.remove(book)
            return {"message":"Book deleted successfully"}
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")