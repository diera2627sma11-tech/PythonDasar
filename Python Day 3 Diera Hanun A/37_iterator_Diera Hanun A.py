class MyNumber:
    def __iter__(self):
        self.a = 1
        return self
    
    def __next__(self):
     x = self.a
     return x
    
    mycalss = MyNumbers()
    myliter = iter(myclass)
    
    print(next(myliter))
    print(next(myliter))
    print(next(myliter))
    print(next(myliter))
    print(next(myliter))