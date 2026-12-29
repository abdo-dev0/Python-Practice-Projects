import csv
import os


fileName = input('add file name:')
while True:
    if fileName.strip() == '':
        print('dont leave him empty!')
        fileName = input('add file name:')
    else:
        break

def create():
    if not os.path.exists(fileName):
        with open(fileName, 'x')as sales:
                print(f'The file ->{fileName}<- wasnt found, so we created a new one.')
    else:
        print('the file is here')
create()
def loop():
    maxQ = 0
    maxR = 0
    QBproduct = {}
    ROcategory = {}
    maxQ2 = 0
    Bestseller = ''
    with open(fileName, 'r') as sales:
        found = False
        reader = csv.reader(sales)
        reader = list(reader)
        if reader == []:
            print('the file is empty!')
            return maxQ, maxR, QBproduct, ROcategory, maxQ2, Bestseller

        else:
            sales.seek(0)
            reader = csv.reader(sales)
            next(reader)


            for Date, Product, Category, Quantity, Unit_Price in reader:
                try:
                    int(Quantity)
                    maxQ = maxQ + int(Quantity)
                    if Product in QBproduct:
                        QBproduct[Product] += int(Quantity)
                    else:
                        QBproduct[Product] = int(Quantity)

                    if QBproduct[Product] > maxQ2:
                        maxQ2 = QBproduct[Product]
                        Bestseller = Product

                except:
                    found = True
                    continue
                try:
                    int(Unit_Price)
                except:
                    found = True
                    continue


                price = int(Quantity) * int(Unit_Price)
                maxR = maxR + price

                if Category in ROcategory:
                    ROcategory[Category] += price
                else:
                    ROcategory[Category] = price


    if found:
        print('But there are wrongs in values!')
    return maxQ, maxR, QBproduct, ROcategory, maxQ2, Bestseller



def search():
    with open(fileName, 'r') as sales:
        reader = csv.reader(sales)
        reader = list(reader)
        if reader == []:
            print('the file is empty!')
            return
        else:
            sales.seek(0)
            reader = csv.reader(sales)
            next(reader)
        reader = list(reader)
        name = input('add Product name:')
        while True:
            found = False

            for i in reader:
                if name == i[1]:
                    print(i)
                    found = True

            if found:
                print('the Product is here')
                break
            if name.strip() == '':
                print('dont leave him empty!')
                name = input('add Product name:')
            else:
                print('there is no name like this in Products!')
                name = input('add Product name:')

maxQ, maxR, QBproduct, ROcategory, maxQ2, Bestseller = loop()
def menu():
    while True:
        print('-' * 15)
        print('1. Total Sales ')
        print('2. Total Revenue ')
        print('3. Search for Product ')
        print('4. Bestseller ')
        print('5. Revenue By Category ')
        print('6. Quantity Sold By Product Type ')
        print('7. Exit ')
        print('-'*15)
        choice = input('choose:')

        if choice == '1':
            print('Total Sales :', maxQ)
        elif choice == '2':
            print('Total Revenue :', maxR)
        elif choice == '3':
            search()
        elif choice == '4':
            print('Bestseller :', Bestseller)
        elif choice == '5':
            print('Revenue By Category :', ROcategory)
        elif choice == '6':
            print('Quantity Sold By Product Type :', QBproduct)
        elif choice.strip() == '':
            print('dont leave him empty!')
        elif choice == '7':
            break
        else:
            print('INVALID CHOICE')

menu()
