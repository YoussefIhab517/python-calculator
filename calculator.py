class Calculator:
    def __init__(self):    
        self.current_input:str = ""
        self.first_operand:float = None
        self.operator:str = None

    def input_digit(self,digit):
        #concat not addition
        self.current_input += digit
    def set_operator(self,operator):
        if self.operator == None:
            self.operator = operator
            self.first_operand = float(self.current_input)
            self.current_input = ""
        else:
            #if an operator already exist calculate the restult before updating
            self.first_operand = self.calculate()
            self.current_input = str(self.first_operand)
            self.operator = None
            if operator == "=":
                return
            self.set_operator(operator)
    def calculate(self):
        second_operand = float(self.current_input)
        if self.operator == "+":
            return self.first_operand + second_operand
        elif self.operator == "-":
            return self.first_operand - second_operand
        elif self.operator == "*":
            return self.first_operand * second_operand
        elif self.operator == "/":
            return self.first_operand / second_operand

    def clear(self):
        self.current_input = ""
        self.first_operand = None
        self.operator = None

calc = Calculator()
calc.input_digit("1")
calc.input_digit("1")
calc.set_operator("+")
calc.input_digit("3")
calc.set_operator("*")
calc.input_digit("2")
calc.set_operator("-")
calc.input_digit("2")
calc.set_operator("=")
print(calc.current_input) #result return 26.0