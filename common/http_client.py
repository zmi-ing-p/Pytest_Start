# http client

class HttpClient:
    def __init__(self, session):
        # 接收 fixture 传进来的 session 对象，不再自己创建
        self.session = session

    def get(self, url, **kwargs):
        return self.session.get(url, **kwargs)

    def set_token(self, token):
        self.session.headers.update({"Authorization": f"Bearer {token}"})
    
    def post(self, url, **kwargs):
        
        return self.session.post(url, **kwargs)