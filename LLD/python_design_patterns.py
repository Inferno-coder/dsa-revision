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

# Factory Pattern
class Email:
  def sendOTP(self,msg):
    print(f"{msg} via Email")

class SMS:
  def sendOTP(self,msg):
     print(f"{msg} via SMS")

def notify(channel):
  if(channel == 'email'):
    return Email()
  if(channel == 'sms'):
    return SMS()

per1=notify('email').sendOTP('hey pradeep, new message for you')
per2=notify('sms').sendOTP('hey pradeep, new message for you')


#--------------------------------------------------------- Design Pattern -------------------------------------------------------

