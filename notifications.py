# -*- coding: utf-8 -*-
"""
Created on Fri Apr  3 13:42:55 2026

@author: arnau

Gestion des notifications
"""

# Notification par email
class Email_Notification:
    def __init__(self, email):
        self.email = email
        
    def send(self,message):
        print(f"Email envoyé à {self.email} : {message}")
        
class SMS_Notification:
    def __init__(self, sms):
        self.sms = sms
    
    def send(self,message):
        print(f"SMS envoyé à {self.sms} : {message}")
        
class Internal_Notification:
    def __init__(self,notif):
        self.notif = notif
        
    def send(self,message):
        print(f"Notification envoyé à {self.notif} : {message}")