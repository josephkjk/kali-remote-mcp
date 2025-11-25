import requests

class KaliClient:
    def __init__(self, server_url):
        self.url = server_url.rstrip("/")

    def run_command(self, cmd):
        r = requests.post(self.url + "/run", json={"command": cmd})
        return r.json().get("output")

    def create_file(self, path, content=""):
        r = requests.post(self.url + "/create_file",
                          json={"path": path, "content": content})
        return r.json()

    def read_file(self, path):
        r = requests.post(self.url + "/read_file",
                          json={"path": path})
        return r.json()

    def make_directory(self, path):
        r = requests.post(self.url + "/mkdir",
                          json={"path": path})
        return r.json()