from fastapi import FastAPI

test = FastAPI()

@test.get("/")
def first_function():
    return {'message':
                {
                    'name':'Hello World!'
                 }
            }

@test.get("/about")
def test_function():
    return {'message':'test_function!'}