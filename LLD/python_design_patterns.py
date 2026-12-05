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
p4=Parking(PeakHourParking())
print(p4.bill(2))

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


#Observer pattern
class OrderItem:
  def __init__(self):
    self.listeners=[]

  def subscribe(self,fn):
    self.listeners.append(fn)

  def publish(self,oid):
    for fn in self.listeners:
      fn(oid)

o1=OrderItem()
o1.subscribe(lambda oid: print(f"checking for {oid}"))
o1.subscribe(lambda oid: print(f"cooking for {oid}"))
o1.subscribe(lambda oid: print(f"out of delivery for {oid}"))
o1.publish("ORD-101")

#--------------------------------------------------------- Design Pattern -------------------------------------------------------

# Singleton design pattern
class Testing:
  _inst=None
  def __new__(cls):
    if cls._inst == None:
      cls._inst = super().__new__(cls)
      cls.env="prod"
    return cls._inst

t1=Testing()
t2=Testing()

print(t1 is t2)
print(t2.env)

#--------------------------------------------------------- Design Pattern -------------------------------------------------------
