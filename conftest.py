# conftest.py
import pytest
import requests
from common.http_client import HttpClient
from common.config_loader import get_token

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

# - `http_session`：fixture，产出一个干净的请求袋子（requests.Session）
# - `authenticated_client`：也是 fixture，它的任务是：
# 拿到这个袋子，往里面放上 token 通行证，做成一个已经登录好的客户端

@pytest.fixture
def authenticated_client(http_session):

    client = HttpClient(http_session)

    token = get_token()
    client.set_token(token)

    return client