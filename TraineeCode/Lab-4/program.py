from cache import Cache

class Program:
    @staticmethod
    def main(args):
        # 1st Call: Will ask for input because capacity is 0
        print("MAX_CAPACITY is " + str(Cache.get_max_capacity()))

        # 2nd Call: Will NOT ask for input, will return the saved value
        print("MAX_CAPACITY is " + str(Cache.get_max_capacity()))

        # 3rd Call: Will NOT ask for input
        print("MAX_CAPACITY is " + str(Cache.get_max_capacity()))

        input() 

if __name__ == "__main__":
    Program.main([])