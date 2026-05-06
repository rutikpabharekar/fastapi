from fastapi import Body, FastAPI, Response, status, HTTPException
from pydantic import BaseModel
from random import randrange
from typing import Optional


emp_data = [{'name':'savu','age':26,'city':'Mumbai','phone':8097787988,'married': False,'id':1},{'name':'rutik','age':26,'city':'Mumbai','phone':8692960167,'married': False,'id':2}]

class EmployeeDetails(BaseModel):
    name: str
    age: int 
    city: str 
    phone: Optional[int] = None
    married: bool = False


class EmployeeDetailsUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None 
    city: Optional[str] = None
    phone: Optional[int] = None
    married: Optional[bool] = False


test = FastAPI()

@test.get('/employeedetails')
def get_all_employee():
    return {'data': emp_data}


@test.post('/employeedetails', status_code=status.HTTP_201_CREATED)
def create_employee(data:EmployeeDetails):
    data_dict = data.dict()
    print('Received employee details:', data)
    print('Received employee details:', data_dict)
    data_dict.update({'id':randrange(0,10000000)})
    emp_data.append(data_dict)

    return {'message': f"Successfully Created Employee {data}"}

@test.get('/employeedetails/{id}')
def get_specific_employee(id:int):
    result = [i for i in emp_data if id == i['id']]
    if result:
        return {'RESULT': result }
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'ID {id} was not found in the database')
        # response.status_code = status.HTTP_404_NOT_FOUND

def get_id(a):
    return a['id'] == id

def get_index(id):
    result = None
    for i, dict in enumerate(emp_data):
        if dict['id'] == id:
            result = i
    return result

@test.delete('/employeedetails/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(id:int):
    index = get_index(id)
    print(index)
    if index != None:
        emp_data.pop(index)
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Post with id {id} not found')
    # return {'RESULT': f'Successfully Deleted Post with id {id}'}

# @test.patch('/employeedetails/{id}')
# def patch_employeedetails(id:int, data:EmployeeDetailsUpdate):
#     index = get_index(id)
#     if not index:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Post with id {id} not found')
#     print(data.dict())
#     emp_data[index] = emp_data[index].update(data.dict())
#     print(emp_data[index])
#     return {'RESULT': f"Successfully Updated details for the {emp_data[index]['name']}"}

# def update_dict(id, new_values):
#     index = get_index(id)
#     emp_data[index] = emp_data[index].update(new_values)
#     return emp_data[index]

@test.put('/employeedetails/{id}')
def update_employee(id:int, data:EmployeeDetailsUpdate):
    index = get_index(id)
    if index == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Post with id {id} not found')
    data_new = data.dict()
    data_new['id'] = id
    emp_data[index] = data_new
    return {'RESULT': f"Successfully Updated details for the {emp_data[index].get('name', False)}\n {emp_data[index]}"}

# @test.post('/employeedetails')
# def employee_details(payload:EmployeeDetails):
#     employee_list = []
#     for employee in payload:
#         print('Received employee details:', employee)
#         if not employee.get('name'):
#             return {'error': 'Employee name is required'}
#         employee_list.append(employee.get('name'))
#     return {'message': f"Successfully Creates Employee {', '.join(employee_list)}"}

