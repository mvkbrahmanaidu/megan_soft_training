def greet():
    print("Hello, team!")
 
# The wrapper (decorator)
def add_banner(original_func):
    def wrapper():
        print("***** START *****")
        original_func()          # Runs greet()
        print("***** END *****")
    return wrapper
 
# Manually wrap greet
greet = add_banner(greet)
greet()



def login_required(func):
    def wrapper(logged_in):
        if logged_in:
            func()
        else:
            print("Please login first!")
    return wrapper

@login_required
def profile():
    print("Welcome to your profile!")
profile(True)
profile(False)



#before meeting starts display the welcome mesasge after thank you
def meeting():
    print("Discssion on the project")
def add_welcome(func):
    def wrapper():
        print("welcome to the meeting")
        func()
        print("thank you for joining!")
    return wrapper
meeting=add_welcome(meeting)
meeting()

#same with decerator arguments
def add_message(func):
    def wrapper():
        print("welcome to the meeting")
        func()
        print("thank you for joining")
    return wrapper()
@add_message
def meeting():
    print("discussion on the project")
meeting()


# check student passed  before displaying result or not
def student_result(marks):
    print("student passed with",marks,"marks")
def checkmarks(func):
    def wrapper(marks):
        if marks>=40:
            func(marks)
        else:
            print("student failed")
    return wrapper
student_result=checkmarks(student_result)
student_result(75)
student_result(89)
student_result(36)

#same with decerator
def check_marks(func):
    def wrapper(marks):
        if marks>=35:
            func(marks)
        else:
            print("student failed")
    return wrapper
@check_marks
def studentresult(marks):
    print("student passed with",marks,"marks")
studentresult(77)
studentresult(34)

#MOVIE THEATRE
def movie():
    print("Movie is playing")
def theatre(func):
    def wrapper():
        print("Please silence your phones")
        func()
        print("Thank you for watching")
    return wrapper
movie = theatre(movie)
movie()



def theatre(func):
    def wrapper():
        print("Please silence your phones")
        func()
        print("Thank you for watching")
    return wrapper
@theatre
def movie():
    print("movie is playing")
movie()