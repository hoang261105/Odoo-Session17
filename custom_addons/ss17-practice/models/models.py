# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class ss17-practice(models.Model):
#     _name = 'ss17-practice.ss17-practice'
#     _description = 'ss17-practice.ss17-practice'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100


from . import book
from . import course
from . import student
from . import product
from . import employee