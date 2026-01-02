class ResultFinder:
    """
    Constructor: Initialize private fields
    """
    def __init__(self):
        self._marks1 = 0
        self._marks2 = 0
        self._marks3 = 0

    """
    Property for Marks 1 (Getter and Setter)
    """
    @property
    def marks1(self):
        return self._marks1

    @marks1.setter
    def marks1(self, value):
        if value < 0:
            print("Marks cannot be negative. Setting to 0.")
            self._marks1 = 0
        else:
            self._marks1 = value

    """
    Property for Marks 2 (Getter and Setter)
    """
    @property
    def marks2(self):
        return self._marks2

    @marks2.setter
    def marks2(self, value):
        if value < 0:
            print("Marks cannot be negative. Setting to 0.")
            self._marks2 = 0
        else:
            self._marks2 = value

    """
    Property for Marks 3 (Getter and Setter)
    """
    @property
    def marks3(self):
        return self._marks3

    @marks3.setter
    def marks3(self, value):
        if value < 0:
            print("Marks cannot be negative. Setting to 0.")
            self._marks3 = 0
        else:
            self._marks3 = value

    """
    Method to calculate the total of the marks
    """
    def get_total(self):
        return self._marks1 + self._marks2 + self._marks3

    """
    Method to calculate the average of the marks
    """
    def get_average(self):
        return self.get_total() / 3.0

    """
    Method to determine the result
    """
    def get_result(self):
        # Logic: Pass if all subjects are >= 35, else Fail
        if self._marks1 >= 35 and self._marks2 >= 35 and self._marks3 >= 35:
            return "Pass"
        else:
            return "Fail"

    """
    Method to display marks obtained
    """
    def display_marks(self):
        print("Marks entered------------- ")
        print("Marks 1 : " + str(self.marks1))
        print("Marks 2 : " + str(self.marks2))
        print("Marks 3 : " + str(self.marks3))
        print("Total : " + str(self.get_total()))
        print("Average : " + str(self.get_average()))
        print("Result : " + self.get_result())