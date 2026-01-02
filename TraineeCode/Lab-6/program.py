from swap_data import SwapData

class Program:
    @staticmethod
    def main(args):

        print("Enter Number 1 : ")
        val1 = int(input())

        print("Enter Number 2 : ")
        val2 = int(input())

        obj = SwapData()
    
        obj.number1 = val1
        obj.number2 = val2

        obj.display_values("Numbers before Swapping :")

        obj.swap_values()

        obj.display_values("Numbers after Swapping :")
        
        input() 

if __name__ == "__main__":
    Program.main([])