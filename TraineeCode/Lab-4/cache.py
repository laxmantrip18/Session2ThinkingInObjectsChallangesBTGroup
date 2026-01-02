class Cache:
    # Class variable acting as shared memory
    _MAX_CAPACITY = 0

    """
    Static method to get the maximum capacity of the cache
    """
    @staticmethod
    def get_max_capacity():
        # Check if the capacity is still the default value (0)
        # This block runs ONLY if the cache hasn't been set up yet.
        if Cache._MAX_CAPACITY == 0:
            print("Enter the Max Capacity for the cache:")
            
            val = int(input())
            
            Cache._MAX_CAPACITY = val
            
        print("Returning MAX_CAPACITY")
        return Cache._MAX_CAPACITY