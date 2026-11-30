# conftest.py
import pytest
import requests

@pytest.fixture
# 默认 function 作用域：每条测试用例都会创建一个新的会话
def http_session():
    # 前置：创建会话
    session = requests.Session()
    print("=== 开始，创建 http session ===")

    # 把session传给测试用例
    yield session

    # 当前测试用例结束后，关闭会话
    session.close()
    print("=== 结束，http session 已关闭 ===")
