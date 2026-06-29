"""
1.Endpoint hiện tại: @app.get("/students")
2.Vì sao khi gọi GET /students lại bị lỗi 404 Not Found ?
-- Vì khi get thì nó là student nhưng là số ít. Khi tester khi gọi students(số nhiều) thì FasAPI ko tìm thấy route nào trùng
3.Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
--  Theo chuẩn thiết kế RESTful API, khi muốn lấy hoặc thao tác trên danh sách/tập hợp tài nguyên, đường dẫn phải là số nhiều
4.Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
-- Vì student[0] trả về vị trí đầu tiên 
5.API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
Đường dẫn chuẩn: GET /students
"""
# from fastapi import FastAPI
# app = FastAPI()
# students = [
#     {"id": 1, "name": "An"},
#     {"id": 2, "name": "Binh"},
#     {"id": 3, "name": "Cuong"},
# ]
# @app.get("/student")
# def get_student():
#     return students[0]
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_student():
    return students