from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # 解决跨域问题

# 初始化 FastAPI 应用
app = FastAPI()

# 【关键】允许前端跨域访问后端（前后端分离必须加）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 开发环境允许所有来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

# 测试接口：返回数据给前端
@app.get("/api/hello")
def hello():
    return {"message": "你好！我是 Python 后端返回的数据"}

# 示例：接收前端参数并返回
@app.get("/api/user")
def get_user(name: str):
    return {"username": name, "age": 20, "msg": "查询成功"}

# 启动命令：uvicorn main:app --reload