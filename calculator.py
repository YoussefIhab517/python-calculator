class Calculator:
    def __init__(self):    
        self.current_input:str = ""
        self.first_operand:float = None
        self.operator:str = None
        self.writing:bool = True

    def input(self,digit):
        if digit in ['1','2','3','4','5','6','7','8','9','0','.']:
            if self.writing:
                self.current_input += digit
            else:
                self.current_input = ""
                self.writing = True
                self.current_input += digit
        elif digit in ['/','*','-','+','=']:
            self.set_operator(digit)
        elif digit == 'C':
            self.clear()
        elif digit == 'Back':
            self.backspace()
    def set_operator(self,operator):
        if self.operator is None:
            self.operator = operator
            if self.current_input == "":
               return 
            self.first_operand = float(self.current_input)
            self.current_input = ""
        else:
            if self.current_input == "":
                self.operator = None
                self.set_operator(operator)
                return
            self.first_operand = self.calculate()
            self.current_input = str(self.first_operand)
            self.operator = None
            if operator == "=":
                self.writing = False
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
            if second_operand == 0:
                self.writing = False
                return float('inf')
            return self.first_operand / second_operand

    def clear(self):
        self.current_input = ""
        self.first_operand = None
        self.operator = None
    def backspace(self):
        if self.current_input == "":
            return
        else:
            temp =self.current_input[:-1]
            self.current_input = temp
        return