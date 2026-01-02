class SwapData:
    """
    Constructor: Initialize private variables
    """
    def __init__(self):
        self._number1 = 0
        self._number2 = 0

    """
    Property for Number 1 (Getter and Setter)
    """
    @property
    def number1(self):
        return self._number1

    @number1.setter
    def number1(self, value):
        self._number1 = value

    """
    Property for Number 2 (Getter and Setter)
    """
    @property
    def number2(self):
        return self._number2

    @number2.setter
    def number2(self, value):
        self._number2 = value

    """
    Method to swap numbers of the class
    """
    def swap_values(self):
        self.number1, self.number2 = self.number2, self.number1

    """
    Method to display the numbers before and after swapping
    """
    def display_values(self, str_msg):
        print(str_msg)
        print("Number 1 = " + str(self.number1))
        print("Number 2 = " + str(self.number2))