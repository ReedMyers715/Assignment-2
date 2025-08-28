def Main():
    peopleAttending = int(input("How many people will be attending your cookout?: "))
    hotDogs = int(input("How many hot dogs will each person be eating?: "))
    HOT_DOGS_PER_PACKAGE = 8
    BUNS_PER_PACKAGE = 10
    hotDogCount = 0
    bunCount = 0

    while bunCount < (hotDogs*peopleAttending):
        hotDogCount = hotDogCount + 8

    while hotDogCount < (hotDogs*peopleAttending):
        bunCount = bunCount + 10

    leftoverHotDogs = hotDogCount - (hotDogs*peopleAttending)
    leftoverBuns = bunCount - (hotDogs*peopleAttending)

    print("You will need " + str(hotDogCount/HOT_DOGS_PER_PACKAGE) + " packages of hot dogs")
    print("You will need " + str(bunCount/BUNS_PER_PACKAGE) + " packages of buns")
    print("You will have " + str(leftoverHotDogs) + " left over")
    print("You will have " + str(leftoverBuns) + " left over")

Main()