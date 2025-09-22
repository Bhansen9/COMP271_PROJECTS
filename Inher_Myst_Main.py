from Inheritance_Classes import Arya
from Inheritance_Classes import Oberyan
from Inheritance_Classes import Brienne
from Inheritance_Classes import Tyrion

def main():
    thrones = [Oberyan(), Arya(), Brienne(), Tyrion()]
    #for each of the object above show the results of their behaviors
    for i in range(len(thrones)):
        print('Element', i)
        thrones[i].a()          #call the a method
        print()
        print(thrones[i])       #uses __str__
        print()
        thrones[i].b()          #call the b method
        print('Done')
        print()

main()       