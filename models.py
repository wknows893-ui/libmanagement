from pydantic import BaseModel,model_validator,EmailStr,Field
from typing import Optional,List
from datetime import date

class Address(BaseModel) :

    street : str
    city : str
    state : str
    pin : str

class Membership(BaseModel) :

    membership_status : bool

    transaction_id : Optional[str] = None
    amount : Optional[int] = None
    valid_upto : Optional[date] = None

    @model_validator(mode = 'after')
    def membership_validator(self) :
      
      if self.membership_status :

        if not all([self.transaction_id,self.amount,self.valid_upto]) :
           raise ValueError('if you are a member ypu must enter all the necessary details')
        
      else :
        if any([self.transaction_id,self.amount,self.valid_upto]) :
           raise ValueError("those who are not memebers should not give their transaction id's.... ")
           
      return self
    

class Member(BaseModel) :
   
   name : str
   age : Optional[int] = Field(None,ge = 12,le = 120)
   email : EmailStr
   contacts : str
   address : Address
   membership : Membership

class Book(BaseModel) :
    
    book_name : str
    book_id : str
    mrp : int = Field(gt = 0)
    genre : Optional[str] = None
    available : bool = True
        
class Loan(BaseModel) :

    member : Member
    book : Book
    borrow_date : date
    returned : bool = False
    
class Library(BaseModel) : 
   books : list[Book]
   members : list[Member]
   loans : list[Loan]