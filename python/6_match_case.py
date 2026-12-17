'''color = input("enter the color: ")
match color:
    case "green":
        print("go")
    case "yellow":
        print("look")
    case "red":
        print("stop")
    case _ :
        print("wrong color")


'''

# match case example
name_of_color = input("enter name of color: ")

match name_of_color:
    case "green":
        print("go")
    case "yellow":
        print("look")
    case "red":
        print("stop")
    case _:
        print("wromg color....")