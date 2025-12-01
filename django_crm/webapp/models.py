from django.db import models
from django.conf import settings

# pull the current user from middleware
from .middleware import get_current_user


# Create your models here.
class Customers(models.Model):

    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100, blank=False)
    last_name = models.CharField(max_length=100, blank=False)
    email = models.EmailField(max_length=100, blank=False)
    phone = models.CharField(max_length=15, blank=False)
    address = models.CharField(max_length=255, blank=True)
    country = models.CharField(max_length=100, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='updated_customers',
        editable=False,
    )

    def save(self, *args, **kwargs):
        """Automatically set `updated_by` to the currently authenticated user.

        This relies on `webapp.middleware.CurrentUserMiddleware` to populate
        a thread-local current user via `get_current_user()`.
        """
        current_user = get_current_user()
        if current_user and getattr(current_user, 'is_authenticated', False):
            # store user on update
            self.updated_by = current_user
        super().save(*args, **kwargs)
    
    class Meta:
        db_table = "CUSTOMERS"
