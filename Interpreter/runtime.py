class RunTimeIO:
    def __init__(self, input_callback=input, output_callback=print):
        self.input_callback = input_callback
        self.output_callback = output_callback

    def write(self, text):
        self.output_callback(str(text))

    def read(self, prompt=""):
        return self.input_callback(prompt)