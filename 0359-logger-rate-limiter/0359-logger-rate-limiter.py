class Logger:

    def __init__(self):

        self.message = {}
        

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        
        if message not in self.message:
            self.message[message] = timestamp
            return True

        old_timestamp = self.message[message]

        if timestamp - old_timestamp >= 10:
            self.message[message] = timestamp
            return True
       
        return False
       
                


# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)





















'''

    def __init__(self):
        self.dict = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        
        if message not in self.dict:
            self.dict[message] = timestamp
            return True
        oldtimestamp = self.dict[message]
        if timestamp - oldtimestamp >= 10:
            self.dict[message] = timestamp
            return True
        return False
'''
