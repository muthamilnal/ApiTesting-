from fastapi import FastAPI
from pydantic import BaseModel

# object of FastAPI
app = FastAPI()

#User data in the form of dictionary, 3 users inside the DataBase
user_data = {
    1:{"name":'Krishna', 'age':13},
    2:{"name":'Muthamil', 'age':12},
    3:{"name":'Selvan', 'age':45},
}

## for name and age i will create pydantic objct
## pydantic object should be child class of BaseModel
class User(BaseModel):
    name : str
    age:int

## Now write the funcatin one by one
# display all user information ==> get operation

@app.get('/gktrainings/v1/users')
def get_users():
    return user_data

## Get only one particular user
@app.get('/gktrainings/v1/users/{user_id}')         # {user_id}, f string, replace with original value
def get_user(user_id:int):
    if user_id in user_data:
        return user_data[user_id]
    return {"message":"User not found"}

# Add user data ==> post
@app.post('/gktrainings/v1/users/add/{user_id}')
def add_user(user_id:int, user:User):
    if user_id in user_data:
        return {"message":"User already existed"}
    user_data[user_id] = user.model_dump()              # Convert pydatic object into dect object(model_dump)
    return {
        "message":"User added successfully...",
        "user": user_data[user_id]
    }
    
# update the user
@app.put('/gktrainings/v1/users/update/{user_id}')
def update_user(user_id:int, user:User):
    if user_id in user_data:
        user_data[user_id] = user.model_dump()

        return {
            "message":"User updated successfully...",
            "user": user_data[user_id]
        }
    else:
        return {"message":"User is not found"}

# delete user\
@app.delete('/gktrainings/v1/users/delete/{user_id}')
def delete_user(user_id:int):
    if user_id in user_data:
        del user_data[user_id]
        return {"message":"User is deleted"}
    else:
        return {"message":"User not found"}
    