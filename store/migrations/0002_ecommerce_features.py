from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [
        ("store", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]
    operations = [
        migrations.AddField(model_name="order",name="user",field=models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.SET_NULL,related_name="shop_orders",to=settings.AUTH_USER_MODEL)),
        migrations.AddField(model_name="order",name="payment_status",field=models.CharField(choices=[("pending","Pending"),("paid","Paid"),("failed","Failed"),("refunded","Refunded")],default="pending",max_length=20)),
        migrations.AddField(model_name="order",name="razorpay_order_id",field=models.CharField(blank=True,max_length=100)),
        migrations.AddField(model_name="order",name="razorpay_payment_id",field=models.CharField(blank=True,max_length=100)),
        migrations.AlterField(model_name="order",name="status",field=models.CharField(choices=[("Placed","Placed"),("Processing","Processing"),("Shipped","Shipped"),("Delivered","Delivered"),("Cancelled","Cancelled")],default="Placed",max_length=30)),
        migrations.CreateModel(name="WishlistItem",fields=[
            ("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),
            ("created_at",models.DateTimeField(auto_now_add=True)),
            ("product",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="wishlisted_by",to="store.product")),
            ("user",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="wishlist_items",to=settings.AUTH_USER_MODEL)),
        ],options={"ordering":["-created_at"]}),
        migrations.AddConstraint(model_name="wishlistitem",constraint=models.UniqueConstraint(fields=("user","product"),name="unique_user_wishlist_product")),
    ]
