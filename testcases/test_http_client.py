from common.http_client import HttpClient
import pytest
from common.config_loader import get_base_url
import allure


# 两个用例测试：

@pytest.mark.parametrize("post_id", [1, 2])
@allure.title("查询帖子并验证作者信息")
def test_get_post(http_session, post_id):
    # 用fixture提供的session实例化HttpClient
    client = HttpClient(http_session)
    url = f"{get_base_url()}/posts/{post_id}"
    with allure.step("请求帖子接口"):
        resp = client.get(url)

    # 断言帖子接口状态码
    assert resp.status_code == 200
    resp_json = resp.json()
    assert resp_json["id"] == post_id

    # 从帖子响应取出 userId
    user_id = resp_json["userId"]

    # 请求用户接口
    user_url = f"{get_base_url()}/users/{user_id}"
    user_resp = client.get(user_url)

    # 断言用户接口
    assert user_resp.status_code == 200
    user_resp_json = user_resp.json()
    assert user_resp_json["id"] == user_id


def test_set_token(http_session):
    client = HttpClient(http_session)
    client.set_token("demo-token")

    # 在这里写断言，检查 Authorization 请求头
    assert http_session.headers.get("Authorization") == "Bearer demo-token"


def test_authorization_header(authenticated_client):
    assert authenticated_client.session.headers.get("Authorization") == "Bearer demo-token"


# **单元测试，完全不发真实网络请求**！
# 目的：验证 `HttpClient` 的 `post` 方法，
#       能不能把地址、参数原封不动传给底层的 session.post。
def test_post_forwards_request(http_session, monkeypatch):
    url = "https://example.test/posts"
    monkeypatch.setattr(http_session, "post", lambda url, **kwargs: (url, kwargs))
    client = HttpClient(http_session)
    result = client.post(url, json={"title": "demo"})
    assert result == (url, {"json": {"title": "demo"}, "timeout": 10})


def test_post_forwards_request_new(http_session, monkeypatch):
    url = "https://example.test/posts"
    monkeypatch.setattr(http_session, "post", lambda url, **kwargs: (url, kwargs))
    client = HttpClient(http_session)
    result = client.post(url, json={"title": "demo"},timeout=3)
    assert result == (url, {"json": {"title": "demo"}, "timeout": 3})

def test_get_uses_default_timeout(http_session, monkeypatch):
    url = "https://example.test/posts"
    monkeypatch.setattr(http_session, "get", lambda url, **kwargs: (url, kwargs))
    client = HttpClient(http_session)
    result = client.get(url)
    assert result == (url, {"timeout": 10})


@allure.title("创建帖子")
def test_create_post(http_session):
    client = HttpClient(http_session)
    title = "pytest demo"
    body = "created by pytest."
    user_id = 1
    url = f"{get_base_url()}/posts"
    with allure.step("发送创建帖子请求"):
        resp = client.post(
            url,
            json={"title": title, "body": body, "userId": user_id},
        )
    assert resp.status_code == 201
    resp_json = resp.json()
    assert resp_json["title"] == title
    assert resp_json["userId"] == user_id




