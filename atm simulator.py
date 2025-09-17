import time
#            Account_Number":["PIN","Balance","Account_Name"]
acc_detail={
            "111111":["1000",1000,"Sant"], 
            "222222":["2000", 1500, "Esakki"]
            }
new="yes"
while new=="yes":
        dict_name={}
        acc_no=input("Enter the Account Number :")
        if acc_no.isdigit():
            if acc_no in dict_name:
                if dict_name[acc_no]>2:
                    print("Account Has been Deactivated Go  to Bank To Reactivate ")
            if acc_no in acc_detail.keys():
                
                pin = input ("Enter the PIN :")
                if pin.isdigit():
                    
                        if pin == acc_detail[acc_no][0]:
                            balance=acc_detail[acc_no][1]
                            acc_name=acc_detail[acc_no][2]
                            time.sleep(1)
                            print("\nWelcome to SANTESAKKI India Bank")
                            print(f"Account Holder : {acc_name}")
                            Operation(acc_no,balance,acc_name)
                        else:
                            if acc_no in dict_name:
                                acc_count=dict_name[acc_no]
                                dict_name[acc_no]=acc_count+1
                            else:
                                dict_name[acc_no]=1
                            time.sleep(1)
                            print("Incorrect PIN ")
                else:
                    time.sleep(0.5)
                    print("Account Number Should be numbers")      
            else:
                time.sleep(1)
                print ("Account Number not recognized")
        else:
            time.sleep(0.5)
            print("Account Number Should be numbers")     
        new=input("Please enter Yes to Continue ELse Cancel")   
def Operation(acc_no,balance,acc_name):
    while True:
        print("Enter to Continue")
        input()
        print ("Your menu for Transactions are: \n 1. Withdraw \n 2. Deposit \n 3. Balance check\n 4.EXIT")
        op= input ("Give input as number :")
        op=op.lower().strip()
        if op=='1'or op=='withdraw':
            print()
            Withdraw = int(input("Enter the amount to Withdraw :"))
            if Withdraw<=balance:
                balance-= Withdraw
                print ("Cash allocating")
                time.sleep(1)
                print ("Cash has been Withdrawn ")
            else:
                time.sleep(0.5)
                print("Insuffcient Balance please check your entered Amount")
            continue
        elif op == "2"or op=='deposit':
            print()
            add=int(input("Enter the amount to be deposited :"))
            balance+=add
            print ("Depositing cash")
            time.sleep(1)
            print ("Your cash has been Deposited")
            continue
        elif op== '3'or op=='balance':
            print()
            print ("Processing Information.")
            time.sleep(1)
            print ("Your Balance amount :", balance)
            continue
        elif op=='4':
            print("Thank You visit again!!")
            break
        else:
            print ("You have choosen wrong option \n Re Enter Operation")
print ("Thank You")
print("By Santhosh Kumar , Esakkiraj")