import sys
from decimal_splitter import DecimalSplitter

class Program:
    @staticmethod
    def main(args):
        if len(args) == 0:
            print("Please provide a number as a command line argument.")
            print("Usage: python program.py <number>")
            return
        try:
            number = float(args[0])
        except ValueError:
            print("Invalid input. Please enter a valid decimal number.")
            return

        # Display the whole and the fractional part from the given number
        print("Number entered is : " + str(number))
        
        whole_part = DecimalSplitter.get_whole(number)
        fraction_part = DecimalSplitter.get_fraction(number)
        
        print("Whole part of the given number is : " + str(whole_part))
        print("Fractional part of the given number is : " + str(fraction_part))

        input("Press Enter to exit...")

if __name__ == "__main__":
    # Pass command line arguments excluding the script name
    Program.main(sys.argv[1:])