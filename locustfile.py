from locust import HttpUser, task, between


class UsuarioTienda(HttpUser):

    wait_time = between(1, 3)

    @task(3)
    def consultar_productos(self):
        self.client.get("/productos")

    @task(2)
    def consultar_estado(self):
        self.client.get("/health")

    @task(2)
    def consultar_version(self):
        self.client.get("/version")

    @task(1)
    def consultar_inicio(self):
        self.client.get("/")