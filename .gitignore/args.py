# def area(*args):
#     print(args)

# area(2,3,4,5)

# def info_display(**info):
#     print(info)

# info_display(name = 'BoBo',age = '21')

def log_message(level,*messages,**details):
    print(f"log Level : {level}")
    for message in messages:
        print(f"Messages : {message}")
    for key,value in details.items():
        print(f"{key} : {value}")

log_message("Info","User Log in","Action : View DashBoard",user_id =111 )