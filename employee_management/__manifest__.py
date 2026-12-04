{
    'name': 'Employee Management',
    'version': '1.0',
    'summary': 'Employee Management System',
    'description': 'A custom module to manage employee records.',
    'category': 'Human Resources',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/employee_actions.xml',
        'views/employee_menus.xml',
    ],
    'installable': True,
    'application': True,
}