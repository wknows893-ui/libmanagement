from models import Address,Membership,Member,Book,Loan,Library 
import datetime 
#add a book
def add_book(lb : Library,bk : Book):
    lb.books.append(bk)

#remove a book
def rem_bk(lb : Library,bk : Book):
    lb.books.remove(bk)

#add a new member
def register_member(lb : Library,mem : Member):
    if mem.membership.membership_status == False :
        raise ValueError('Without Membership registration cannot be completed .')
    for mmm in lb.members : 
        if mmm.email == mem.email :
            raise ValueError('User Alredy Exists !!!') 
    lb.members.append(mem)

#Borrow a book
def brrow_bk(lb : Library,ln : Loan ) :
    if ln.member not in lb.members :
        raise ValueError('User Not Registered...')
    if ln.book not in lb.books : 
        raise ValueError('Book Not Found !!')
    avv = True
    for bkkk in lb.books :
        if bkkk == ln.book :
            if bkkk.available == True :
                avv = False
                bkkk.available = False
                break
    if avv :
        raise ValueError('Book already Borrowed !!')
    lb.loans.append(ln)

#Return a book
def ret_bk(lb : Library,ln : Loan):
    findb = ln.book
    for bmk in lb.books :
        if bmk.book_name == findb.book_name :
            bmk.available = True
            break
    for lnns in lb.loans :
        if lnns == ln :
            lnns.returned = True
            break
#search a book
def srch_bk(bk_name : str,lb : Library) :
    avv = False
    ne = True
    for bkk in lb.books :
        if bkk.book_name == bk_name :
            ne = False
            if bkk.available == True :
                avv = True 
                break
    if ne :
        raise  ValueError("Book doesn't exist")
    if avv :
        print('Book exists and also avaible !')
    else :
         print('Such Book Exists But Currently Unavailable !!!')    


                