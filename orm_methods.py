#create()

self.env['employee_management'].create({
    'name' : 'shruti',
    'email' : "shruti@gmail.com"
})


#search()
employee = self.env['employee_maangement'].search([])

#update()
employee = self.env['employee_management'].browse(1)
employee.write({
    'name' : 'sukoon'
})

#delete()
employee = self.env['employee_management'].browse(1)
employee.unink()


