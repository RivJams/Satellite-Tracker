import random

# Data Generation
# Potential for use of a tuple
def tuplgen1():

    # GENERATE RANDOM SATTELITE COORDINATES BETWEEN -10,000 and 10,000
    # HAVE A FOR LOOP RUN AT LEAST 10,000 TIMES
    coordinates1 =[]

    for i in range(10000):
        x = random.randint(-10000,10000)
        y = random.randint(-10000,10000)
        z = random.randint(-10000,10000)
        coord1 = (x,y,z)
        coordinates1.append(coord1)

    return coordinates1

# TAKE ALL OF THE TUPLES GENERATED IN tuplgen1 AND STORE THEM INTO A LIST

# Retrieves input from the user to start commands
def userin1(coordinates1):

    #DISPLAY A LIST OF OPERATIONS

    # USER NEEDS TO BE ABLE TO:
    # 1: RETRIEVE THE FIRST N DATA POINTS
    # 2: FIND THE HIGHEST ALTITUDE (Z-VALUE)
    # 3: COUNT HOW MANY COORDINATES FALL INTO A GIVEN RANGE (x_min <= x <= x_max)
    # 4: EXIT THE PROGRAM

    # MAKE THE ONES ABOVE IN AN IF-ELSE STATEMENT

    print("1: Get first N coordinates")
    print("2: Find highest altitude")
    print("3: Count coordinates in X range")
    print("4: End Program")

    choice1 = input("Please insert a command: ")
    if choice1 == "1":
        n = int(input("Please insert the number of coordinates: ")) #Easy way to get user input and instantly store that value to n
        for i in range(n): #The for loop itrates 'n' times
            print(coordinates1[i]) #Displays the first 'n' coordinates

    elif choice1 == "2":
        height1 = max(coordinates1, key=lambda item: item[2]) #Found an easy way to find the largest z-value and still display the whole tuple at "https://stackoverflow.com/questions/13145368/how-to-find-the-maximum-value-in-a-list-of-tuples"
        print("The highest altitude is at: ", height1)

    elif choice1 == "3":
        max1 = int(input("Enter Max X Coordinate: "))
        min1 = int(input("Enter Min X Coordinate: "))


def main():
    print("Welcome to the SpaceCoders' VLA Tracking Program!")
    coordinates1 = tuplgen1()
    userin1(coordinates1)

if __name__ == "__main__":
    main()
