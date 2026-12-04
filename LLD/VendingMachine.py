
class Product:
    def __init__(self,pId,pName,pPrice):
        self.pId=pId
        self.pName=pName
        self.pPrice=pPrice

# ---------------------------------------------- INVENTORY  ----------------------------------------------

class Inventary:
    def __init__(self):
        #product= {
        # p1: {
        #     product:Product,
        #     quantity: 2,
        # }
        #}
        self.products={} 

    def getProduct(self,pId):
        item = self.products.get(pId)
        return item["product"] if item else None

    def isAvailable(self,pId):
        item = self.products.get(pId)
        return item is not None and item["quantity"]>0

    def removeProduct(self,pId):
        return self.products.pop(pId,None)

    def addProduct(self,product,quantity):
        if product.pId in self.products:
            self.products[product.pId]["quantity"] += quantity
        else:
            self.products[product.pId] = {
                "product": product,
                "quantity": quantity
            }

    def restock(self, product_id, quantity):
        item = self.products.get(product_id)
        if item is None:
            return False
        item["quantity"] += quantity
        return True



# ---------------------------------------------- MONEY BANK  ----------------------------------------------

class MoneyBank:
    
    def __init__(self):
        self.denominations = {
            1: 10,
            2: 10,
            5: 10,
            10: 10,
            20: 5,
            50: 2,
            100: 2
        }

    def addMoney(self,denomination,count):
        self.denominations[denomination]=self.denominations.get(denomination,0)+count

    def getBalance(self):
        bal=0
        values= [den * count for den,count in self.denominations.items()]
        return sum(values)

    def canProvideChange(self,amount):
        remaining = amount
        for den, count in sorted(self.denominations.items(),reverse=True):
            notesCount= remaining // den
            noteToUse=min(notesCount,count)
            remaining-= noteToUse * den
        
        return remaining == 0
    
    def despenceChange(self,amount):
        remaining = amount
        if not self.canProvideChange(amount):
            return None

        for den, count in sorted(self.denominations.items(),reverse=True):
            notesCount= remaining // den
            noteToUse=min(notesCount,count)

            if(noteToUse > 0):
                self.denominations[den]-=noteToUse
                remaining-= noteToUse * den
