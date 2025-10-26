class RoleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        if hasattr(view_func, 'view_class') and hasattr(view_func.view_class, 'role_required'):
            role_required = view_func.view_class.role_required
            if not request.user.is_authenticated:
                from django.shortcuts import redirect
                from django.contrib import messages
                messages.error(request, 'Please login to access this page.')
                return redirect('accounts:login')
            
            if request.user.role not in role_required:
                from django.shortcuts import render
                return render(request, '403.html', status=403)