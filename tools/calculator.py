from tools.base_tool import Tool

class CalculatorTool(Tool):
    def run(self, input_data):
        try:
            return str(eval(input_data))
        except:
            return "Invalid calculation"
