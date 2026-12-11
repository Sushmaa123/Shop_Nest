from .models import Category
def cart_summary(request):
    cart=request.session.get("cart",{})
    return {"cart_count":sum(int(q) for q in cart.values()),"nav_categories":Category.objects.all()}
