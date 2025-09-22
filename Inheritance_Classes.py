class Arya:
    def __init__(self):
        pass

    def a(self) -> None:
        print('Arya-a')
    
    def b(self) -> None:
        self.a()
        print('Arya-b')

    def __str__(self) -> str:
        return 'Arya'
    
class Oberyan(Arya):
    def __init__(self):
        super().__init__()

    def b(self) -> None:
        print('Oberyn-b')
        super().b()

    def __str__(self):
        return 'Oberyn'
    
class Tyrion(Arya):
    def __init__(self):
        super().__init__()
    
    def a(self) -> None:
        super().a()
        print('Tyrion-a')

class Brienne(Oberyan):
    def __init__(self):
        super().__init__()
    
    def a(self) -> None:
        print('Brienne-a')



    

