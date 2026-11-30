BEGIN

    OUTPUT "Enter your first name"
    INPUT firstName

    OUTPUT "Enter your last name"
    INPUT lastName

    OUTPUT "Enter the number of characters (5-15)"
    INPUT numberOfCharacters

    WHILE numberOfCharacters < 5 OR numberOfCharacters > 15
        OUTPUT "Invalid number. Please enter between 5 and 15"
        INPUT numberOfCharacters
