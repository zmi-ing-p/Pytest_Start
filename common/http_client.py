# http client


class HttpClient:
    DEFAULT_TIMEOUT = 10

    
    def __init__(self, session):
        # 接收 fixture 传进来的 session 对象，不再自己创建
        self.session = session

    def get(self, url, **kwargs):
        kwargs.setdefault("timeout", self.DEFAULT_TIMEOUT)
        return self.session.get(url, **kwargs)

    def set_token(self, token):
        self.session.headers.update({"Authorization": f"Bearer {token}"})
    
    def post(self, url, **kwargs):
        kwargs.setdefault("timeout", self.DEFAULT_TIMEOUT)
        return self.session.post(url, **kwargs)