from django.http import HttpResponseForbidden


def vendor_required(view_func):
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_vendor():
            return HttpResponseForbidden("Vendor access required.")
        return view_func(request, *args, **kwargs)

    return _wrapped


def buyer_required(view_func):
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_buyer():
            return HttpResponseForbidden("Buyer access required.")
        return view_func(request, *args, **kwargs)

    return _wrapped
