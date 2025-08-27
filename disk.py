import requests
import os


class Disk:

    def __init__(self, token):
        self.token__ = token
        self.headers__ = {'Content-Type': 'application/json', 'Accept': 'application/json', 'Authorization': f'OAuth {token}'}

    def upload(self, disk_path, computer_path, filename):
        return
        url = "https://cloud-api.yandex.net/v1/disk/resources/upload"
        responce = requests.get(f"{url}?path={disk_path}&overwrite=True", headers=self.headers__)

        with open(computer_path, 'rb') as f:
            link = responce.json()["href"]
            requests.put(f"{link}?path={disk_path}", files={'file': f})
        return responce.json()["href"]

    def download(self, disk_path, computer_path, filename):
        return
        url = "https://cloud-api.yandex.net/v1/disk/resources/download"
        responce = requests.get(f"{url}?path={disk_path}", headers=self.headers__)
        with open(computer_path, "wb") as f:
            f.write(requests.get(responce.json()["href"]).content)
        return responce.json()["href"]






disk = Disk(token=None)