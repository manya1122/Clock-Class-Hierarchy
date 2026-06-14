from Clock import Clock
from CalendarClock import CalendarClock
from TimezoneClock import TimezoneClock

print("=" * 50)
print("NIT5150 - OOP Assignment")
print("=" * 50)

# -------------------------
# TASK 1 - Clock
# -------------------------
print("\n--- TASK 1: Clock ---")

print("\nTest 1: Default constructor")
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

# -------------------------
# TASK 2 - CalendarClock
# -------------------------
print("\n--- TASK 2: CalendarClock ---")

print("\nTest 1: Default constructor")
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

# -------------------------
# TASK 3 - TimezoneClock
# -------------------------
print("\n--- TASK 3: TimezoneClock ---")

print("\nTest 1: Default constructor")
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

print("\n" + "=" * 50)
print("All Tasks Done!")
print("=" * 50)
