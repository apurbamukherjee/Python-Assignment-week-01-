data = input("enter something: ")

if data.isdigit():
    data = int(data)
    print("it is integer: ")
    
else: 
    try: 
        data= float(data)
        print("it is float: ")
    except: 
        print("it is string: ")
        
        print("final datatype: ", type(data))