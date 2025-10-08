class bank:
    def __init__(self):
        self.name='ajay'
        self.__bal=1000
        self.__pin=1234

        self.atm_card='no'
        self.request='null'

        self.check_book='no'
        self.req='null'

        self.account='using'


    def check_balance(self,current_pin):
        if self.__pin==current_pin:
            print(self.__bal)
            if self.__bal>=100:
                print('your account is active')
            else:
                print('your account is frozen')


    def with_draw(self,cur_pin,amount):
        if self.__pin==cur_pin and amount<=self.__bal:
            self.__bal-=amount
            print(self.__bal)
        else:
            print('insufficient balance')


    def deposite_amount(self,pin,amount):
        if self.__pin==pin:
            self.__bal+=amount
            print(self.__bal)

        else:
            print('invalid pin')


    def atm(self,name):
        if self.name==name and self.atm_card=='no':
            self.request='your atm card request accepted'
            self.atm_card='now you have atm card'
            print(self.atm_card)
            print(self.request)

        else:
            print('already requested')


    def check(self,name):
        if self.name==name and self.check_book=='no':
            self.req='your check_book request accepted'
            self.check_book='now you have check book'
            print(self.check_book)
            print(self.req)

        else:
            print('already requested')


    def freeze(self):
        if self.account=='using':
            print('your account is freezen')
        else:
            print('your account is already freezen')


    def unfreeze(self):
        if self.account=='using':
            print('your account is unfreezen')
        else:
            print('your account is already active')

x=bank()
x.check_balance(1234)
x.with_draw(1234,500)
x.deposite_amount(1234,1000)
x.atm('ajay')
x.check('ajay')
x.freeze()
x.unfreeze()
