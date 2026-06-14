from Clock import Clock


class CalendarClock(Clock):

    DAYS_IN_MONTH = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, day=1, month=1, year=2000, hour=0, minute=0, second=0):
        super().__init__(hour, minute, second)
        self.setYear(year)
        self.setMonth(month)
        self.setDay(day)

    @staticmethod
    def isLeapYear(year):
        if year % 100 == 0:
            return year % 400 == 0
        elif year % 4 == 0:
            return True
        return False

    @staticmethod
    def daysInMonth(month, year):
        if month == 2 and CalendarClock.isLeapYear(year):
            return 29
        return CalendarClock.DAYS_IN_MONTH[month]

    def setYear(self, y):
        if y < 1:
            self.year = 1
        elif y > 3000:
            self.year = 3000
        else:
            self.year = y

    def setMonth(self, m):
        if m < 1:
            self.month = 1
        elif m > 12:
            self.month = 12
        else:
            self.month = m

    def setDay(self, d):
        max_day = CalendarClock.daysInMonth(self.month, self.year)
        if d < 1:
            self.day = 1
        elif d > max_day:
            self.day = max_day
        else:
            self.day = d

    def getYear(self):
        return self.year

    def getMonth(self):
        return self.month

    def getDay(self):
        return self.day

    def toString(self):
        date = f"{self.day:02d}/{self.month:02d}/{self.year:04d}"
        time = super().toString()
        return f"{date} {time}"

    def __str__(self):
        return self.toString()

    def addDays(self, d):
        if d < 0:
            return
        self.day += d
        while self.day > CalendarClock.daysInMonth(self.month, self.year):
            self.day -= CalendarClock.daysInMonth(self.month, self.year)
            self.month += 1
            if self.month > 12:
                self.month = 1
                self.year += 1
                if self.year > 3000:
                    self.year = 3000
                    return

    def addMonths(self, m):
        if m < 0:
            return
        self.month += m
        while self.month > 12:
            self.month -= 12
            self.year += 1
            if self.year > 3000:
                self.year = 3000
                return
        max_day = CalendarClock.daysInMonth(self.month, self.year)
        if self.day > max_day:
            self.day = max_day

    def addYears(self, y):
        self.year = self.year + y
        if self.year < 1:
            self.year = 1
        if self.year > 3000:
            self.year = 3000
        max_day = CalendarClock.daysInMonth(self.month, self.year)
        if self.day > max_day:
            self.day = max_day


# Driver
if __name__ == "__main__":

    print("Test 1: Default constructor")
    cc = CalendarClock()
    print(cc)

    print("\nTest 2: CalendarClock(2, 6, 2020, 14, 30, 0)")
    cc = CalendarClock(2, 6, 2020, 14, 30, 0)
    print(cc)

    print("\nTest 3: Leap year checks")
    print("2000 leap?", CalendarClock.isLeapYear(2000))
    print("1900 leap?", CalendarClock.isLeapYear(1900))
    print("2024 leap?", CalendarClock.isLeapYear(2024))
    print("2023 leap?", CalendarClock.isLeapYear(2023))

    print("\nTest 4: addDays - 31/01/2020 + 1 day")
    cc = CalendarClock(31, 1, 2020)
    cc.addDays(1)
    print(cc)

    print("\nTest 5: addDays - 31/12/2020 + 1 day")
    cc = CalendarClock(31, 12, 2020)
    cc.addDays(1)
    print(cc)

    print("\nTest 6: addMonths - 31/01/2020 + 1 month")
    cc = CalendarClock(31, 1, 2020)
    cc.addMonths(1)
    print(cc)

    print("\nTest 7: addMonths - 01/11/2020 + 3 months")
    cc = CalendarClock(1, 11, 2020)
    cc.addMonths(3)
    print(cc)

    print("\nTest 8: addYears - 29/02/2020 + 1 year")
    cc = CalendarClock(29, 2, 2020)
    cc.addYears(1)
    print(cc)

    print("\nTest 9: addSeconds inherited - 01/01/2020 23:59:55 + 10 seconds")
    cc = CalendarClock(1, 1, 2020, 23, 59, 55)
    cc.addSeconds(10)
    print(cc)
