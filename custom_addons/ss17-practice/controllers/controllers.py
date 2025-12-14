# -*- coding: utf-8 -*-
# from odoo import http


# class Ss17-practice(http.Controller):
#     @http.route('/ss17-practice/ss17-practice', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ss17-practice/ss17-practice/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ss17-practice.listing', {
#             'root': '/ss17-practice/ss17-practice',
#             'objects': http.request.env['ss17-practice.ss17-practice'].search([]),
#         })

#     @http.route('/ss17-practice/ss17-practice/objects/<model("ss17-practice.ss17-practice"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ss17-practice.object', {
#             'object': obj
#         })

