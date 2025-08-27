def Main():
    people_attending = int(input("How many people will be attending your cookout?: "))
    hot_dogs = int(input("How many hot dogs will each person be eating?: "))
    hot_dogs_per_package = 8
    buns_per_package = 10

    hotDogPackages = hot_dogs/hot_dogs_per_package
    bunPackages = hot_dogs/buns_per_package
    leftoverHotDogs = (hotDogPackages * hot_dogs_per_package) - hot_dogs
    leftoverBuns = (bunPackages * buns_per_package) - hot_dogs

    print("You will need " + str(hotDogPackages) + " packages of hot dogs")
    print("You will need " + str(bunPackages) + " packages of buns")
    print("You will have " + str(leftoverHotDogs) + " left over")
    print("You will have " + str(leftoverBuns) + " left over")

Main()