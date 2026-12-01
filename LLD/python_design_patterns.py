#--------------------------------------------------------- Design Pattern -------------------------------------------------------

## Strategy Design Pattern
class NormalHourParking:
  def calculate(self,hours):
    return hours*20

class PeakHourParking:
  def calculate(self,hours):
    return hours*50

class Parking:
  def __init__(self,strategy):
    self.strategy=strategy

  def bill(self,hours):
    return self.strategy.calculate(hours)

p1=Parking(NormalHourParking())
print(p1.bill(2))
p2=Parking(NormalHourParking())
print(p2.bill(4))
p3=Parking(PeakHourParking())
print(p3.bill(2))

#--------------------------------------------------------- Design Pattern -------------------------------------------------------
