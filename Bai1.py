

from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/")
def get_students():
    return {
        "suc" : True,
        "message": "Danh sách sinh viên: ",
        "student": students
    }