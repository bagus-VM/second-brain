.class public Primes
.super java/lang/Object 
.method public <init>()V 
    aload_0 
    invokespecial java/lang/Object/<init>()V 
    return 
.end method 

.method public static main([Ljava/lang/String;)V 
    .limit locals 5
    .limit stack 3

; local 0:  String[] args
; local 1:  int n
; local 2:  int i
; local 3:  int j
; local 4:  boolean[] A

    aload_0
    iconst_0
    aaload
    invokestatic java/lang/Integer/parseInt(Ljava/lang/String;)I
    istore_1

    iload_1
    iconst_1
    iadd
    newarray boolean
    astore 4    ; A = new boolean[n+1]
    
    iconst_2
    istore_2	; i=2
    goto checkI
loopI:
    aload 4
    iload_2
    baload      ; A[i]

    ifne notprime
    getstatic java/lang/System/out Ljava/io/PrintStream; 
    iload_2
    invokevirtual java/io/PrintStream/println(I)V

    iload_2
    istore_3    ; j=i
    goto incJ
loopJ:
    aload 4
    iload_3
    iconst_1
    bastore     ; A[j] = 1
incJ:
    iload_3
    iload_2
    iadd       ; j+i
    dup
    istore_3   ; j=j+i
    iload_1
    if_icmple loopJ
notprime:
    iinc 2 1
checkI:
    iload_2
    iload_1
    if_icmple loopI 

    return
.end method
