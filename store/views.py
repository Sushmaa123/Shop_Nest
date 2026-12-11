from decimal import Decimal
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserChangeForm
from django.db import transaction
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme
from .models import Category, Product, Order, OrderItem, WishlistItem
from .forms import SignUpForm, SignInForm, ProfileForm

def signup(request):
    if request.user.is_authenticated: return redirect("home")
    form=SignUpForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        user=form.save(); login(request,user)
        messages.success(request,"Your ShopNest account has been created.")
        return redirect("home")
    return render(request,"store/auth_form.html",{"form":form,"page_title":"Create your account","intro":"Join ShopNest.","button_label":"Create account","auth_mode":"signup"})

def signin(request):
    if request.user.is_authenticated: return redirect("home")
    form=SignInForm(request, data=request.POST or None)
    if request.method=="POST" and form.is_valid():
        login(request,form.get_user())
        target=request.POST.get("next") or request.GET.get("next")
        if target and url_has_allowed_host_and_scheme(target,allowed_hosts={request.get_host()}): return redirect(target)
        return redirect("home")
    return render(request,"store/auth_form.html",{"form":form,"page_title":"Welcome back","intro":"Sign in to continue shopping.","button_label":"Sign in","auth_mode":"signin","next":request.GET.get("next","")})

@require_POST
def signout(request):
    logout(request); messages.info(request,"You have been signed out."); return redirect("home")

@login_required
def profile(request):
    if request.method=="POST":
        form=ProfileForm(request.POST,instance=request.user)
        if form.is_valid():
            form.save(); messages.success(request,"Profile updated."); return redirect("profile")
    else: form=ProfileForm(instance=request.user)
    return render(request,"store/profile.html",{"form":form})

def _cart_details(request):
    cart=request.session.get("cart",{})
    products=Product.objects.filter(id__in=cart.keys(),is_active=True).select_related("category")
    rows=[]; total=Decimal("0.00")
    for product in products:
        qty=max(1,int(cart.get(str(product.id),1)))
        line=product.price*qty
        rows.append({"product":product,"quantity":qty,"line_total":line}); total+=line
    return rows,total

def home(request):
    categories=Category.objects.all(); products=Product.objects.filter(is_active=True).select_related("category")
    query=request.GET.get("q","").strip()
    if query: products=products.filter(name__icontains=query)
    selected=request.GET.get("category")
    if selected: products=products.filter(category__slug=selected)
    return render(request,"store/home.html",{"categories":categories,"products":products,"query":query,"selected_category":selected})

def category(request,slug):
    selected=get_object_or_404(Category,slug=slug)
    return render(request,"store/home.html",{"categories":Category.objects.all(),"products":Product.objects.filter(category=selected,is_active=True),"selected_category":slug,"page_title":selected.name})

def product_detail(request,slug):
    product=get_object_or_404(Product,slug=slug,is_active=True)
    wished=request.user.is_authenticated and WishlistItem.objects.filter(user=request.user,product=product).exists()
    return render(request,"store/product_detail.html",{"product":product,"wished":wished})

@require_POST
def add_to_cart(request,product_id):
    product=get_object_or_404(Product,id=product_id,is_active=True)
    cart=request.session.get("cart",{}); key=str(product.id)
    cart[key]=min(int(cart.get(key,0))+1,product.stock)
    request.session["cart"]=cart
    messages.success(request,f"{product.name} added to your cart.")
    return redirect(request.META.get("HTTP_REFERER","home"))

def cart(request):
    rows,total=_cart_details(request)
    return render(request,"store/cart.html",{"rows":rows,"total":total})

@require_POST
def update_cart(request,product_id):
    product=get_object_or_404(Product,id=product_id)
    try: qty=int(request.POST.get("quantity",1))
    except ValueError: qty=1
    cart=request.session.get("cart",{})
    if qty<=0: cart.pop(str(product_id),None)
    else: cart[str(product_id)]=min(qty,product.stock)
    request.session["cart"]=cart
    return redirect("cart")

@require_POST
def remove_from_cart(request,product_id):
    cart=request.session.get("cart",{}); cart.pop(str(product_id),None); request.session["cart"]=cart
    return redirect("cart")

@login_required
@require_POST
def wishlist_toggle(request,product_id):
    product=get_object_or_404(Product,id=product_id,is_active=True)
    item,created=WishlistItem.objects.get_or_create(user=request.user,product=product)
    if not created: item.delete(); messages.info(request,"Removed from wishlist.")
    else: messages.success(request,"Added to wishlist.")
    return redirect(request.META.get("HTTP_REFERER","wishlist"))

@login_required
def wishlist(request):
    items=WishlistItem.objects.filter(user=request.user).select_related("product")
    return render(request,"store/wishlist.html",{"items":items})

@login_required
def checkout(request):
    rows, total = _cart_details(request)
    if not rows:
        messages.info(request, "Your cart is empty.")
        return redirect("home")

    if request.method == "POST":
        name = request.POST.get("customer_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        address = request.POST.get("address", "").strip()
        if not all([name, email, phone, address]):
            messages.error(request, "Complete all delivery details.")
        elif any(row["quantity"] > row["product"].stock for row in rows):
            messages.error(request, "One or more products no longer have enough stock.")
        else:
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user,
                    customer_name=name,
                    email=email,
                    phone=phone,
                    address=address,
                    total=total,
                    status="Placed",
                    payment_status="pending",
                )
                for row in rows:
                    OrderItem.objects.create(
                        order=order,
                        product=row["product"],
                        quantity=row["quantity"],
                        unit_price=row["product"].price,
                    )
            return redirect("mock_payment", order_id=order.id)

    return render(request, "store/checkout.html", {
        "rows": rows,
        "total": total,
        "initial_name": request.user.get_full_name() or request.user.username,
        "initial_email": request.user.email,
    })


@login_required
def mock_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if order.payment_status == "paid":
        return redirect("order_detail", order_id=order.id)
    return render(request, "store/payment.html", {"order": order})


@login_required
@require_POST
def mock_payment_result(request, order_id):
    outcome = request.POST.get("outcome")
    if outcome not in {"success", "failure", "cancel"}:
        messages.error(request, "Invalid mock payment result.")
        return redirect("mock_payment", order_id=order_id)

    with transaction.atomic():
        order = get_object_or_404(
            Order.objects.select_for_update(), id=order_id, user=request.user
        )
        if order.payment_status == "paid":
            return redirect("order_detail", order_id=order.id)

        if outcome == "success":
            order_items = list(order.items.select_related("product"))
            unavailable = [
                item.product.name for item in order_items
                if item.product.stock < item.quantity
            ]
            if unavailable:
                messages.error(request, "Insufficient stock for: " + ", ".join(unavailable))
                return redirect("order_detail", order_id=order.id)
            for item in order_items:
                Product.objects.filter(pk=item.product_id).update(
                    stock=F("stock") - item.quantity
                )
            order.payment_status = "paid"
            order.status = "Placed"
            order.save(update_fields=["payment_status", "status"])
            request.session["cart"] = {}
            messages.success(request, "Mock payment successful! Your order is confirmed. No real money was charged.")
        elif outcome == "failure":
            order.payment_status = "failed"
            order.save(update_fields=["payment_status"])
            messages.warning(request, "Mock payment failed. No money was charged. You can retry the payment.")
        else:
            messages.info(request, "Payment cancelled. No money was charged.")

    if outcome == "cancel":
        return redirect("order_history")
    return redirect("order_detail", order_id=order.id)


@login_required
@require_POST
def payment_verify(request,order_id):
    # Kept as a compatibility endpoint for any existing Razorpay test integration.
    order=get_object_or_404(Order,id=order_id,user=request.user)
    if order.payment_status == "paid":
        return redirect("order_detail", order_id=order.id)
    messages.error(request, "Razorpay verification is not enabled. Use ShopNest Mock Payment.")
    return redirect("mock_payment", order_id=order.id)

@login_required
def order_history(request):
    return render(request,"store/orders.html",{"orders":Order.objects.filter(user=request.user)})

@login_required
def order_detail(request,order_id):
    order=get_object_or_404(Order.objects.prefetch_related("items__product"),id=order_id,user=request.user)
    return render(request,"store/order_detail.html",{"order":order})

@login_required
@require_POST
def cancel_order(request,order_id):
    order=get_object_or_404(Order,id=order_id,user=request.user)
    if order.status=="Placed" and order.payment_status=="paid":
        order.status="Cancelled"; order.save(update_fields=["status"])
        messages.success(request,"Cancellation request recorded. Contact support for refund processing.")
    else: messages.error(request,"This order can no longer be cancelled online.")
    return redirect("order_detail",order_id=order.id)

def order_success(request,order_id):
    if request.user.is_authenticated: return redirect("order_detail",order_id=order_id)
    return redirect("signin")

def staff_required(user): return user.is_staff
@login_required
@user_passes_test(staff_required)
def dashboard(request):
    context={"products":Product.objects.count(),"categories":Category.objects.count(),"orders":Order.objects.count(),"pending":Order.objects.filter(payment_status="pending").count(),"recent_orders":Order.objects.order_by("-created_at")[:8]}
    return render(request,"store/dashboard.html",context)
