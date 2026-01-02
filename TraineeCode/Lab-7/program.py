from result_finder import ResultFinder

class Program:
    @staticmethod
    def main(args):
        print("Enter Marks for Subject 1:")
        m1 = int(input())
        
        print("Enter Marks for Subject 2:")
        m2 = int(input())
        
        print("Enter Marks for Subject 3:")
        m3 = int(input())

        finder = ResultFinder()
        
        finder.marks1 = m1
        finder.marks2 = m2
        finder.marks3 = m3

        finder.display_marks()

        input()


if __name__ == "__main__":
    Program.main([])