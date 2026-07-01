'''
Sum digits 2

Scrivere un programma che, dato un intero non negativo n, 
stampa la somma delle cifre di n. 

Ad esempio, se n = 356, il programma stampa 14 (ovvero l'intero 
ottenuto come 3+5+6).

A differenza dell'esercizio "Sum digits", si chiede esplicitamente che 
il programma operi su n definito come intero, considerando 
le sue singole cifre come numeri interi e non stringhe.
'''
def sum_digits_2 (n):
    somma = 0
    while n > 0:
        somma += n % 10
        n//= 10
    return somma 

if __name__ == "__main__":
    n = int(input("inserisci un valore intero: "))

    print (f'la somma degli elementi del numero {n} è: {sum_digits_2(n)}')
