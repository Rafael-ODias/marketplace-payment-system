class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
        return cls._instance

    def registrar(self, mensagem: str) -> None:
        print(f"[CHECKOUT_LOG] {mensagem}")
