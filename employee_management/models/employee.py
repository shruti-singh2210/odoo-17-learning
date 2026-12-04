from odoo import models, fields


class Employee(models.Model):
    _name = 'employee.management'
    _description = 'employe_management'

    name = fields.Char(string = "Employee Name")
    email = fields.Char(string = "Email")
    phone = fields.Char(string = "Phone")
    age = fields.Integer(string = "Age")
    salary = fields.Float(string = "Salary")
    joining_date = fields.Date(string = "Date")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ],
    string = "Gender"
    )
    address = fields.Text(string = "Address")
    status = fields.Boolean(string = "Status", default = True)


    #crud operation 
def practice_crud(self):
    employee = self.env['employee.management'].search([('name', '=', 'Rahul')])
    if employee:
        employee.write({
            'salary' : 45000,
        })

    employee = self.env['employee.management'].search([('salary', '>', 30000)])
     
    for emp in employee:
        print(emp.name, emp.salary)


