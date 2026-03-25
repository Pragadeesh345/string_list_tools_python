#string_tools
#sum of digits in list
def sum_digits(s):
    total=0
    for i in s:
        if i.isdigit():
            total+=int(i)   
    return total




# count Letters,digits,symbols
def count_Types(s):
    letters_count=0
    digit_count=0
    symbols_count=0
    for ch in s:
        if ch.isalpha():
            letters_count+=1
        elif ch.isdigit():
            digit_count+=1
        else:
            symbols_count+=1
    return letters_count,digit_count,symbols_count



#reverse string
def reverse_string(s):
    rev=""
    for ch in s:
        rev=ch+rev
    return rev


#remove spaces
def remove_spaces(s):
    spaces=" "
    removed_spaces=""
    for ch in s:
        if ch not in spaces:
            removed_spaces+=ch
    return removed_spaces


# Extract digits from string
#return as List
def Extract_digits(s):
    digits=[]
    for ch in s:
        if ch.isdigit():
            c=int(ch)
            digits.append(c)
    return digits


#List tools
# count vowels in list of words

def vowel_count(x):
    vowels="aeiouAEIOU"
    v_count=0
    for ch in x:
        word=ch
        for c in word:
            if c in vowels:
                v_count+=1
    return v_count



# Filter even  and odd numbers in list
def filter_even_odd(x):
    even_numbers=[]
    odd_numbers=[]
    for ch in x:
        if ch%2==0:
            even_numbers.append(ch)
        else:
            odd_numbers.append(ch)
    return even_numbers,odd_numbers



#count Elements in list
def count_elemnts(x):
    element_count=0
    for ch in x:
        element_count+=1
    return element_count



#sum of list
def sum_list(x):
    list_total=0
    for ch in x:
        list_total+=ch
    return list_total


def main():
    print("1.String Tools")
    print("2.List Tools")

    option=int(input("enter your option:"))   

    s=""
    x=[]

    if option == 1:
        s=input("enter your string:")   
    else:
        x=input("enter your list:")

        result=[]
        n=""

        for ch in x:
            if ch.isdigit():
                n+=ch
            else:
                if n!="":
                    result.append(int(n))
                    n=""
        if n!="":
            result.append(int(n))

        x=result


    while True:
        print("////////////////////////////")
        print("1 sum digits")
        print("2 count types")
        print("3 reverse string")
        print("4 remove spaces")
        print("5 Extract digits")
        print("6 count list")
        print("7 filter even and odd")
        print("8 sum list")
        print("9 vowels in words")
        print("0 exit")
        print("////////////////////////////")


        choice=int(input("enter your choice : "))

        if choice == 1:
            total=sum_digits(s)   
            print("Sum of digits:",total)

        elif choice == 2:
            letters_count,digit_count,symbols_count=count_Types(s)
            print("Letters:",letters_count)
            print("Digits:",digit_count)
            print("Symbols:",symbols_count)

        elif choice == 3:
            rev=reverse_string(s)
            print("Reversed:",rev)

        elif choice == 4:
            removed_spaces=remove_spaces(s)
            print("Removed:",removed_spaces)

        elif choice == 5:
            digits=Extract_digits(s)
            print("Digits:",digits)

        elif choice == 6:
            element_count=count_elemnts(x)
            print("Count:",element_count)

        elif choice == 7:
            even_numbers,odd_numbers=filter_even_odd(x)
            print("Even:",even_numbers)
            print("Odd:",odd_numbers)

        elif choice == 8:
            list_total=sum_list(x)
            print("Sum:",list_total)

        elif choice == 9:
            v_count=vowel_count(x)
            print("Vowels:",v_count)

        elif choice == 0:
            break


main()
