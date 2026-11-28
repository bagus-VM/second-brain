.class public SumUp
.super java/lang/Object 
.method public <init>()V   ; every class needs a constructor
    aload_0                ; call the constructor of the super class
    invokespecial java/lang/Object/<init>()V 
    return 
.end method 

.method public static main([Ljava/lang/String;)V 
    .limit locals 3   ; reserve for 3 locals (1 argument + 2 variables)
    .limit stack 3    ; maximal operand stack depth is 3
    iconst_0
    istore_2	; local var 2 for the sum
    iconst_0
    istore_1    ; local var 1 for the loop counter
l:
    iload_1
    iload_2
    iadd        ; add loop counter to sum
    istore_2    ; and store to sum
    iinc 1 1    ; increment loop counter
    iload_1     ; load loop counter
    bipush 100  ; and 100 onto stack
    if_icmple l ; and branch if loop counter is <= 100

    getstatic java/lang/System/out Ljava/io/PrintStream; 
    iload_2
    invokevirtual java/io/PrintStream/println(I)V
    return
.end method
