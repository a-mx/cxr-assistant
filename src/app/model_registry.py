class ModelRegistry:
    def __init__(self):
        self.generator = None

    def init_app(self, app):
        from inference.generator import Generator
        self.generator = Generator(
            app.config["GENERATOR_MODEL_PATH"]
        )