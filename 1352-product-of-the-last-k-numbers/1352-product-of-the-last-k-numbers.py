class ProductOfNumbers:
    def __init__(self):
        self.stream = [1]
        self.size = 0    

    def add(self, num: int) -> None:
        if num == 0:
            self.stream = [1]
            self.size = 0
        else:
            self.stream.append(num*self.stream[-1])
            self.size += 1
        
    def getProduct(self, k: int) -> int:
        n = self.size
        if k > n:
            return 0
        else:
            return self.stream[-1]//self.stream[n-k]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)