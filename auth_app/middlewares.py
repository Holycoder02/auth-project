#****************** Authentication Middleware ******************#

from urllib import request

from django.shortcuts import redirect


def auth(view_function):
    def wrapped_view(request, *args, **kwargs):
            if request.user.is_authenticated == False:  # Check if the user is not authenticated
                  return redirect('login') # Redirect to the login page if the user is not authenticated
            return view_function(request, *args, **kwargs)  # Call the original view function if the user is authenticated
    return wrapped_view 

# __________________Guest user_____________
def guest(view_function):
      def wrapped_view(request, *args, **kwargs):
            if request.user.is_authenticated:
                  return redirect('dashboard') 
            return view_function(request, *args, **kwargs)
      return wrapped_view