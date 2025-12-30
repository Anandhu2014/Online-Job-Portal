from django.shortcuts import redirect

from django.contrib import messages

def permitted_users(roles):
    
    def decorator(fn):
        
        def wrapper(request, *args, **kwargs):

            if not request.user.is_authenticated:
                
                return redirect('dashboard')

            if request.user.role in roles:
                
                return fn(request, *args, **kwargs)

            messages.error(request, "You do not have permission to access this page.")
            
            return redirect('dashboard')

        return wrapper
    
    return decorator
