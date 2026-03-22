countryDb={}

while True:
    print("1.Insert")
    print("2.Display all countries")
    print("3.Display all capitals:")
    print("4.get capital")
    print("5.delete")

    choice=int(input("Enter your choice:"))

    if choice==1:
        country=input("Enter country name:").upper()
        capital=input("Enter capital name:").upper()
        countryDb[country]=capital
    elif choice==2:
        print(list(countryDb.keys()))
    elif choice==3:
        print(list(countryDb.values()))
    elif choice==4:
        country=input("Enter country:").upper()
        print (countryDb.get(country))
    elif choice==5:
        country=input("Enter country:").upper()
        del(countryDb[country])

    else:
        break    
