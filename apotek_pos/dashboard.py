from django.utils.translation import gettext_lazy as _
from grappelli.dashboard import modules, Dashboard


class CustomIndexDashboard(Dashboard):
    """
    Custom index dashboard for Apotek POS
    """
    
    def init_with_context(self, context):
        # Append a group for "Master Data"
        self.children.append(modules.Group(
            _('Master Data'),
            column=1,
            collapsible=True,
            children=[
                modules.AppList(
                    _('Master Data'),
                    column=1,
                    collapsible=False,
                    models=('master.*',),
                ),
            ]
        ))
        
        # Append a group for "Inventory Management"
        self.children.append(modules.Group(
            _('Inventory Management'),
            column=1,
            collapsible=True,
            children=[
                modules.AppList(
                    _('Inventory'),
                    column=1,
                    collapsible=False,
                    models=('inventory.*',),
                ),
            ]
        ))
        
        # Append a group for "Sales & Transactions"
        self.children.append(modules.Group(
            _('Sales & Transactions'),
            column=1,
            collapsible=True,
            children=[
                modules.AppList(
                    _('Sales'),
                    column=1,
                    collapsible=False,
                    models=('sales.*',),
                ),
            ]
        ))
        
        # Append a group for "User Management"
        self.children.append(modules.Group(
            _('User Management'),
            column=2,
            collapsible=True,
            children=[
                modules.AppList(
                    _('Users & Accounts'),
                    column=1,
                    collapsible=False,
                    models=('django.contrib.auth.*', 'accounts.*'),
                ),
            ]
        ))
        
        # Append a link list module for "Quick Links"
        self.children.append(modules.LinkList(
            _('Quick Links'),
            column=2,
            children=[
                {
                    'title': _('Current Stock'),
                    'url': '/admin/inventory/currentstock/',
                    'external': False,
                },
                {
                    'title': _('Create Sale'),
                    'url': '/admin/sales/sale/add/',
                    'external': False,
                },
                {
                    'title': _('Create Purchase Order'),
                    'url': '/admin/inventory/purchaseorder/add/',
                    'external': False,
                },
                {
                    'title': _('Stock In'),
                    'url': '/admin/inventory/stockin/',
                    'external': False,
                },
            ]
        ))
        
        # Append a recent actions module
        self.children.append(modules.RecentActions(
            _('Recent Actions'),
            limit=10,
            collapsible=False,
            column=2,
        ))
