from fastapi import FastAPI

app = FastAPI()

text_post = {1: {"title:" "test 01", "zipcode:" "venue123"}}

@app.get("/BookList")
def book_list():
    return {"This is the list of books"}

@app.post("/BookCreate")
def book_create():
    return {"Create Book"}

@app.put("/BookUpdate")
def book_update():
    return {"Update Book"}

@app.delete("/BookDelete")
def book_delete():
    return {"Delete Book"}

@app.get("/post/{id}")
def get_post(id: int):
    return text_post.get(id)