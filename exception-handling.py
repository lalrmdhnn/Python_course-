from builtins import ZeroDivisionError

try:
    numerator = int(input("Enter a number to be divided :"))
    denominator = int(input("Enter a number to be divide by :"))
    result = numerator / denominator
    print(result)
except ZeroDivisionError:
    print("you cant divide by zero idiot")
except ValueError:
    print("enter an integer dummy")
except Exception:
    print("something went wrong :)")
else:
    print(result)
finally:
    print("will always execute")