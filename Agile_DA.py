
#11 11 11  11 11 11
new_prize=0
original_prize=(int(input("enetr the product original prize :: ")))
festival_discount=(input("enter the festival to see your discount (diwali,chirstmas,none) :: "))
member_discount=(input("enter the member_type to see your discount (gold,silver,none):: "))
coupon=(input("if you have the coupon or not (yes/no):: "))
if festival_discount.lower()=="none"and member_discount.lower()=="none" :
    if coupon.lower()=="no":
        print(" no discount discount is available for you guys !!")
        print("the prize after discount is :: ",original_prize)
    elif coupon.lower()=="yes":
        print(" you have the coupon discoount bro guys 1!!")
        new_prize=original_prize*0.05
        original_prize-=new_prize
        print(" the total prize after your discount is :: ",original_prize)
elif festival_discount.lower()=="none" and member_discount.lower()=="silver":
    if coupon.lower()=="yes":
        print("you have onle member_type discount guys !! ")
        new_prize=original_prize*(0.10+0.05)
        original_prize-=new_prize
        print(" the total prize after your discount is :; ",original_prize)
    elif coupon.lower()=="no":
        print("you have only member_type discount guys !! ")
        new_prize=original_prize*(0.10)
        original_prize-=new_prize
        print(" the total prize after your discount is :; ",original_prize)

elif festival_discount=="diwali"and member_discount.lower()=="gold":
    if  coupon.lower()=="yes":
        print("you have disount for your festival and member type guy !! ")
        new_prize=original_prize*(0.30+0.15+0.05)
        original_prize=original_prize-new_prize
        print("the toatl prize after your discount is :: ",original_prize)
    elif  coupon.lower()=="no":
        print("you have the discount for your festival and member_type guys !!")
        new_prize=original_prize*(0.30+0.15)
        original_prize=original_prize-new_prize
        print("the total prize after your discount is :: ",original_prize)
elif festival_discount=="diwali" and  member_discount.lower()=="silver":
    if coupon.lower()=="yes":
        print(" you have the discount for your feestival and member_type guys !!")
        new_prize=original_prize*(0.30+0.10+0.05)
        original_prize = original_prize - new_prize
        print("the prize after your discount is :: ",original_prize)
    elif coupon.lower()=="no":
        print(" you have the discount for your festival and member_type guys !!")
        new_prize=original_prize*(0.30+0.10)
        original_prize=original_prize-new_prize
        print(" the total prize after the discount is :: ",original_prize)
elif festival_discount.lower()=="chirstmas" and member_discount.lower()=="gold":
    if  coupon.lower() == "yes":
        print("you hav the discount for your festival and member_type guys !! ")
        new_prize=original_prize*(0.20+0.15+0.05)
        original_prize=original_prize-new_prize
        print("the prize after your disount is :: ",original_prize)
    elif  coupon.lower()=="no":
        print("you have the discount fo your festival and member_type guys !!")
        new_prize=original_prize*(0.20+0.15)
        original_prize=original_prize-new_prize
        print(" the prize after your discount is :: ",original_prize)
elif festival_discount=="chirstmas" and member_discount=="silver":
    if coupon.lower()=="yes":
        print("you have the dicount fo your festival and member_type guys !! ")
        new_prize=original_prize*(0.20+0.10+0.05)
        original_prize=original_prize-new_prize
        print("the total prize after your discount is :: ",original_prize)
    elif coupon.lower()=="no":
        print("you have the discount for your festival and discount_type guys !!")
        new_prize=original_prize*(0.20+0.10)
        oiginal_prize=original_prize-new_prize
        print("the total prize after your discount is :: ",original_prize)