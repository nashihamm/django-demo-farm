from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User, Group
from django.utils.html import format_html
from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'
    fields = ['role', 'employee_id', 'phone', 'address', 'is_active']


class UserAdmin(BaseUserAdmin):
    inlines = [UserProfileInline]
    
    change_form_template = "admin/user/before_form.html"
    
    
    list_display = ['username', 'email', 'first_name', 'last_name', 'role_badge', 'is_staff', 'is_active']
    list_filter = ['is_staff', 'is_active', 'profile__role', 'date_joined']
    
    def role_badge(self, obj):
        if hasattr(obj, 'profile'):
            colors = {
                'admin': '#6610f2',
                'pharmacist': '#0d6efd',
                'cashier': '#198754',
                'warehouse': '#fd7e14',
                'purchasing': '#0dcaf0',
            }
            color = colors.get(obj.profile.role, '#6c757d')
            return format_html(
                '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-size: 11px;">{}</span>',
                color, obj.profile.get_role_display()
            )
        return '-'
    role_badge.short_description = 'Role'


# Unregister default User admin and register custom one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role_badge', 'employee_id', 'phone', 'is_active', 'created_at']
    list_filter = ['role', 'is_active', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'employee_id', 'phone']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('👤 Informasi User', {
            'fields': ('user', ('role', 'employee_id')),
            'description': '🔹 Pilih user dan tentukan role/jabatan. Employee ID untuk identifikasi karyawan.'
        }),
        ('📞 Kontak', {
            'fields': ('phone', 'address'),
            'description': '🔹 Nomor telepon dan alamat karyawan.'
        }),
        ('✅ Status', {
            'fields': ('is_active', ('created_at', 'updated_at')),
            'description': '🔹 Nonaktifkan user jika sudah tidak bekerja (tanpa menghapus data).'
        }),
    )
    
    def role_badge(self, obj):
        colors = {
            'admin': '#6610f2',
            'pharmacist': '#0d6efd',
            'cashier': '#198754',
            'warehouse': '#fd7e14',
            'purchasing': '#0dcaf0',
        }
        color = colors.get(obj.role, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 4px; font-weight: 500;">{}</span>',
            color, obj.get_role_display()
        )
    role_badge.short_description = 'Role'
