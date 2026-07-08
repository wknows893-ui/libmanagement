from models import Address,Membership,Member,Book,Loan,Library 
from services import add_book,rem_bk,register_member,brrow_bk,ret_bk
import datetime 
from typing import Optional,List


Central_Library = Library(
    books = [],
    members = [],
    loans = []
)

def loan_intk() :
    print('------LOAN------')
    email = input('enter your connected email : ')
    found = False
    memb = None
    for mem in Central_Library.members : 
        if mem.email == email :
            found = True
            memb = mem
            break
    if found == False :
        print('REGISTRATION IS REQUIRED TO BORROW A BOOK ‼️')
        return 
    bk_name = input('enter the name of the book : ')
    found = True
    tempb = None
    for bmk in Central_Library.books :
        if bmk.book_name == bk_name :
            found = False
            tempb = bmk
            break
    if found :
        print('No such book exists 🙅🏻 ❌')
        return 
    lnob = Loan( 
        member = memb,
        book = tempb,
        borrow_date= datetime.date.today()
    )
    return lnob

#index : 1 
def reg_member() :

    #address  
    print('-------ADDRESS-------')
    street = input('street : ')
    city = input('city : ')
    state = input('state : ')
    pin = input('pin : ')

    ad_ob = Address(**{'street' : street,'city' : city,'state' : state,'pin' : pin})

    #membership 
    print('-------MEMBERSHIP-------')
    dec = input('want to join membership ?  (y/n) :  ')
    memshi_ob = Membership(**{'membership_status' : False})
    if dec == 'y' :
        tnxn_id = input('transaction id : ')
        amount  = input('amount : ')
        try :
            valid_upto = input('valid up to (DD/MM/YYYY): ') 
            valid_upto = datetime.datetime.strptime(valid_upto,"%d/%m/%Y")
        except :
            ValueError('enter the date in the given format 😃‼️')
        memshi_ob =  Membership(**{'membership_status' : True,'transaction_id' : tnxn_id,'amount' : amount,'valid_upto' : valid_upto})

    #member
    print('---------MEMBER---------')
    name = input('enter your name : ')
    age  = int(input('age : '))
    email = input('email : ')
    contacts = input('contacts : ')

    mem_ob = Member(**{'name' : name,'age' : age,'email' : email,'contacts' : contacts,'address' : ad_ob,'membership' : memshi_ob})
    
    register_member(Central_Library,mem_ob)
    print(mem_ob)
    print('MEMBER REGISTERED SUCCESSFULLY ✅ \n')

#index 2
def adding_book() :
    bookname = input('name of the book : ')
    bookid = input('id : ')
    bookmrp = int(input('price : '))
    genre = input('genre : ')
    
    book_ob = Book(
        book_name = bookname,
        book_id = bookid,
        mrp =bookmrp,
        genre = genre 
    )
    add_book(Central_Library,book_ob)
    print("BOOK ADDED SUCCESSFULLY ✅ \n")

#index 3
def borrow_book() :
    lnob = None
    lnob = loan_intk() 
    if lnob == None  : return 
    brrow_bk(Central_Library,lnob)
    print('LOAN OF BOOK SUCCESSFULLY EXCECUTED! ✅ \n')

#index 4
def return_book() :
    lnob = None
    lnob = loan_intk()
    if lnob == None  : return 
    ret_bk(Central_Library,lnob)
    print('BOOK RETURN DONE ✅ \n')

#index 5
def search_book() :
    bk_nme = input('enter the name of book : ')
    not_found = False
    for bmk in Central_Library.books :
        if bmk.book_name == bk_nme :
            temp = bmk.model_dump()
            print(temp)
            print('TASK SUCCESSFULLY EXECUTED ✅ \n')
            not_found = True
            return
    if not_found :
        print('NO SUCH BOOK FOUND ❌ \n')
while True :
    print(' ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ ')
    print(' |======= LIBRARY =======| ░▒▓ MAIN MENU HOST ▓▒░ | ')
    print(' |  1. Register Member   | ---------------------- | ')   
    print(' |  2. Add Book.         |  [ USER ]: ADMIN       | ')
    print(' |  3. Borrow Book       |  [ CORE ]: ACTIVE      | ')
    print(' |  4. Return Book       |  [  DB  ]: CONNECTED   | ')
    print(' |  5. Search Book       | ---------------------- | ')
    print(' |  6. Exit              | ░▒▓ READY FOR INPUT ▓▒░| ')
    print(' ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ ')
    key = int(input('enter the index to perform an operation 😃 : '))

    if key == 1 :
        reg_member()
    elif key == 2 :
        adding_book()
    elif key == 3 :
        borrow_book()
    elif key == 4 :
        return_book()
    elif key == 5 :
        search_book()
    elif key == 6 :

        break