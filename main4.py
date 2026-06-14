class TV:
    def __init__(self):
        print("Tv is on")
    def __del__(self):
        print("Tv is off")
t = TV()
print("____")

m = TV()
print("*****")
del t
print("######")