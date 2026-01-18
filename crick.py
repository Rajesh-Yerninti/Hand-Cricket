import random
print('---------- WELCOME TO HAND CRICKET ----------')
print("             Let's The Game")
while(True):
 sum,sum2=0,0
 odd_even=input("enter odd or even:").lower()
 if odd_even not in ['odd','even']:
     print('Wrong Input! please enter odd/even')
     continue
 user_inp=int(input("now enter a number for the toss:"))
 com_inp=random.choice([1,2,3,4,5,6])
 print("I choose",com_inp)
 print(com_inp+user_inp)
 if((com_inp+user_inp)%2==0 and odd_even=="even"):
    print("You won toss")
    choose=input("enter bat or bowl").lower()
    if choose not in ['bat','bowl']:
        print('HEY! YOU CHOOSEN WRONG OPTION BROO.')
        print('Please')
        continue
    if(choose=="bat"):
         while(True):
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue

             com_num=random.choice([1,2,3,4,5,6])
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum+=num_ent
             else:
                 break
         print("My target is:",sum+1)
         print("Bowling")
         while(True):
             com_num=random.choice([1,2,3,4,5,6])
             if(sum2>sum):
                 break
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=com_num
             else:
                 break
         print("My total score:",sum2)        
    else:
        while(True):
             com_num=random.choice([1,2,3,4,5,6])
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=com_num
             else:
                 break
        print("Your target is:",sum2+1)
        print("Batting")
        while(True):
             com_num=random.choice([1,2,3,4,5,6])
             if(sum>sum2):
                     break
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             
             
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum+=num_ent
                 
             else:
                 break
        print("Your total score:",sum)        
    if(sum>sum2):
        print("You won the match")
    else:
        print("You lose the match")
 elif((com_inp+user_inp)%2!=0 and odd_even=="odd"):
    print("You won toss")
    choose=input("enter bat or bowl").lower()
    if choose not in ['bat','bowl']:
        print('HEY! YOU CHOOSEN WRONG OPTION BROO.')
        print('Please')
        continue
    if(choose=="bat"):
         while(True):
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             com_num=random.choice([1,2,3,4,5,6])
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum+=num_ent
             else:
                 break
         print("My target is",sum+1)
         print("Your turn for Bowling")
         while(True):
             com_num=random.choice([1,2,3,4,5,6])
             if(sum2>sum):
                 break
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=com_num
             else:
                 break
         print("My total score:",sum2)        
    else:
        while(True):
             com_num=random.choice([1,2,3,4,5,6])
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=com_num
             else:
                 break
        print("Your target is",sum2+1)
        print("Your turn for Batting")
        while(True):
             com_num=random.choice([1,2,3,4,5,6])
             if(sum>sum2):
                      break
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             
             print("I choose",com_num)
             
             if(com_num!=num_ent):
                 sum+=num_ent
                 
             else:
                 break
        print("Your Total score:",sum)        
    if(sum>sum2):
        print("You won the match")
    else:
        print("You lose the match")
 elif(odd_even=="odd" and (com_inp+user_inp)%2==0):
    print("You lose toss")
    comp=random.choice(["bat","bowl"])
    print("I choose",comp)
    if(comp=="bat"):
         while(True):
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             com_num=random.choice([1,2,3,4,5,6])
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum+=com_num
             else:
                 break
         print("Your target is",sum+1)
         print("My turn is Bowling")
         while(True):
             com_num=random.choice([1,2,3,4,5,6])
             if(sum2>sum):
                 break
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=num_ent
             else:
                 break
         print("Your total score:",sum2)        
    else:
        while(True):
             com_num=random.choice([1,2,3,4,5,6])
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=num_ent
             else:
                 break
        print("My target is:",sum2+1)
        print("My turn is Batting")
        while(True):
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             com_num=random.choice([1,2,3,4,5,6])
             print("I choose",com_num)
             if(sum>sum2):
                 break
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum+=com_num
             else:
                 break
        print("My total score:",sum)        
    if(sum>sum2):
        print("You lose the match")
    else:
        print("You won the match")
 elif((com_inp+user_inp)%2!=0 and odd_even=="even"):
    print("You lose toss")
    comp=random.choice(["bat","bowl"])
    print("I choose",comp)
    if(comp=="bat"):
         while(True):
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             com_num=random.choice([1,2,3,4,5,6])
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum+=com_num
             else:
                 break
         print("Your target is",sum+1)
         print("My turn is Bowling")
         while(True):
             com_num=random.choice([1,2,3,4,5,6])
             if(sum2>sum):
                 break
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=num_ent
             else:
                 break
         print("Your total score:",sum2)        
    else:
        while(True):
             com_num=random.choice([1,2,3,4,5,6])
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             print("I choose",com_num)
             if(com_num!=num_ent):
                 sum2+=num_ent
             else:
                 break
        print("My target is:",sum2+1)
        print("My turn is Batting")
        while(True):
             num_ent=int(input("enter a number from 1 to 6:"))
             if num_ent not in [1,2,3,4,5,6]:
               print("invalid number! Please enter from 1 to 6")
               continue
             com_num=random.choice([1,2,3,4,5,6])
             print("I choose",com_num)
             if(sum>sum2):
                 break
             if(com_num!=num_ent):
                 sum+=com_num
             else:
                 break
        print("My total score:",sum)        
    if(sum>sum2):
        print("You lose the match")
    else:
        print("You won the match")
 again=input('Are you want play again (y/n):')
 if(again=='n'):
     print('... ThanK YoU FoR PlayinG ...')
     break
 else:
     print('NeW MatcH begins now')
