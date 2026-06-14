class Clock:

    def __init__(self, hour=0, minute=0, second=0):
        self.setHour(hour)
        self.setMinute(minute)
        self.setSecond(second)

    def setHour(self, h):
        if h < 0:
            self.hour = 0
        elif h > 23:
            self.hour = 23
        else:
            self.hour = h

    def setMinute(self, m):
        if m < 0:
            self.minute = 0
        elif m > 59:
            self.minute = 59
        else:
            self.minute = m

    def setSecond(self, s):
        if s < 0:
            self.second = 0
        elif s > 59:
            self.second = 59
        else:
            self.second = s

    def getHour(self):
        return self.hour

    def getMinute(self):
        return self.minute

    def getSecond(self):
        return self.second

    def toString(self):
        return f"{self.hour:02d}:{self.minute:02d}:{self.second:02d}"

    def __str__(self):
        return self.toString()

    def addSeconds(self, s):
        total = self.hour * 3600 + self.minute * 60 + self.second + s
        total = total % (24 * 3600)
        if total < 0:
            total += 24 * 3600
        self.hour = total // 3600
        self.minute = (total % 3600) // 60
        self.second = total % 60

    def addMinutes(self, m):
        total = self.hour * 60 + self.minute + m
        secs = self.second
        total = total % (24 * 60)
        if total < 0:
            total += 24 * 60
        self.hour = total // 60
        self.minute = total % 60
        self.second = secs

    def addHours(self, h):
        self.hour = (self.hour + h) % 24
        if self.hour < 0:
            self.hour += 24


# Driver
if __name__ == "__main__":

    print("Test 1: Default constructor")
    c = Clock()
    print(c)

    print("\nTest 2: Clock(15, 45, 37)")
    c = Clock(15, 45, 37)
    print(c)

    print("\nTest 3: setHour with invalid values")
    c = Clock()
    c.setHour(-5)
    print("setHour(-5):", c.getHour())
    c.setHour(30)
    print("setHour(30):", c.getHour())

    print("\nTest 4: setMinute and setSecond with invalid values")
    c = Clock()
    c.setMinute(-10)
    c.setSecond(100)
    print("setMinute(-10):", c.getMinute())
    print("setSecond(100):", c.getSecond())

    print("\nTest 5: addSeconds - Clock(23,59,50) + 15 seconds")
    c = Clock(23, 59, 50)
    c.addSeconds(15)
    print(c)

    print("\nTest 6: addSeconds negative - Clock(0,0,10) - 20 seconds")
    c = Clock(0, 0, 10)
    c.addSeconds(-20)
    print(c)

    print("\nTest 7: addMinutes - Clock(22,50,0) + 15 minutes")
    c = Clock(22, 50, 0)
    c.addMinutes(15)
    print(c)

    print("\nTest 8: addHours - Clock(20,30,0) + 6 hours")
    c = Clock(20, 30, 0)
    c.addHours(6)
    print(c)
