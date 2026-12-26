try:
    print(2+"hello")
except TypeError:
    print("Two diffferent datatypes add cheyalemu")
except ZeroDivisionError:
    print("Zero tho division cheyalemu")
except ValueError:
    print("E value ni convert cheyalemu")
except NameError:
    print("E vaiable lekunda access cheyalemu")
else:
    print("No errors found")
finally:
    print("Code execution completed")
