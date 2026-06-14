from Clock import Clock


class TimezoneClock(Clock):

    def __init__(self, hour=0, minute=0, second=0, timezone=0):
        super().__init__(hour, minute, second)
        self.setTimezone(timezone)

    def setTimezone(self, tz):
        if tz < -12:
            self.timezone = -12
        elif tz > 14:
            self.timezone = 14
        else:
            self.timezone = tz

    def getTimezone(self):
        return self.timezone

    def toString(self):
        time = super().toString()
        if self.timezone >= 0:
            tz = f"UTC+{self.timezone}:00"
        else:
            tz = f"UTC{self.timezone}:00"
        return f"{time} {tz}"

    def __str__(self):
        return self.toString()

    def convertToTimezone(self, target_tz):
        diff = target_tz - self.timezone
        new_clock = TimezoneClock(self.hour, self.minute, self.second, target_tz)
        new_clock.addHours(diff)
        return new_clock


# Driver
if __name__ == "__main__":

    print("Test 1: Default constructor")
    tc = TimezoneClock()
    print(tc)

    print("\nTest 2: TimezoneClock(14, 20, 0, 10) - Melbourne")
    tc = TimezoneClock(14, 20, 0, 10)
    print(tc)

    print("\nTest 3: TimezoneClock(9, 20, 0, -5) - US Eastern")
    tc = TimezoneClock(9, 20, 0, -5)
    print(tc)

    print("\nTest 4: Convert 14:20:00 UTC+10 to UTC+8")
    tc = TimezoneClock(14, 20, 0, 10)
    converted = tc.convertToTimezone(8)
    print("Original:", tc)
    print("Converted:", converted)

    print("\nTest 5: Convert 01:00:00 UTC+2 to UTC-5")
    tc = TimezoneClock(1, 0, 0, 2)
    converted = tc.convertToTimezone(-5)
    print("Original:", tc)
    print("Converted:", converted)

    print("\nTest 6: Timezone clamping")
    tc = TimezoneClock(12, 0, 0, 99)
    print("setTimezone(99):", tc.getTimezone())
    tc = TimezoneClock(12, 0, 0, -99)
    print("setTimezone(-99):", tc.getTimezone())

    print("\nTest 7: addSeconds inherited - 23:59:50 UTC+10 + 15 seconds")
    tc = TimezoneClock(23, 59, 50, 10)
    tc.addSeconds(15)
    print(tc)
