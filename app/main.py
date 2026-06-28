from fastapi import FastAPI, Response, status,HTTPException

from fastapi.params import Body
from typing import Optional
from pydantic import BaseModel
from random import randrange

app = FastAPI();

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None  


my_post = [{'title':"hi my name is anna",'content':'welcome to english learning class','id':'1'},
           {"title":"hi my name is madiha","content":'i am english class student','id':'2'}]

def findpost(id):
    for p in my_post:
        if p['id'] == id:
            return p


def find_post_index(id):
    for i, p in enumerate(my_post):
        if p['id'] == id:
            return i

@app.get("/")
def root():
    return {"message": "Hello pyhton World"}

@app.get("/posts")

def post_get():
    return {"message": my_post}


@app.post("/createpost",status_code=status.HTTP_201_CREATED)
def createPost(new_post: Post):
    post_dict = new_post.dict()
    post_dict['id'] = randrange(0,10000000)
    my_post.append(post_dict)
    return {"data":post_dict}

@app.get("/posts/{id}")
def getpostbyid(id, response:Response):
    post = findpost(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with this id{id} not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return{"message":f"post with this id{id} not found"}
    return{"post_id": post}



@app.get("/latestpost")
def getlatestpost():
    latestpost= my_post[len(my_post)-2]
    return("mypost:",latestpost)


@app.delete("/deletepost/{id}",status_code=status.HTTP_204_NO_CONTENT)
def deletepost(id):
    index = find_post_index(id)
    if index is None:
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with this id{id} not exist")
    my_post.pop(index)
    return {"message": "Post deleted successfully"}

@app.put("/updatepost/{id}")
def updatepost(id, post: Post):
    index = find_post_index(id)

    if index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with this id {id} does not exist"
        )

    post_dict = post.dict()
    post_dict['id'] = id
    my_post[index] = post_dict

    return {"message": post_dict}

    
     

     
 


