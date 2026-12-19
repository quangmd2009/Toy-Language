class RunTimeIO:
    def __init__(self, output_callback):
        self.output_callback = output_callback

    def write(self, text):
        self.output_callback(str(text))