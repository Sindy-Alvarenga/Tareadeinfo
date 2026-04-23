country = "costa rica"

if country and  isinstance(country, str):
    country = country.lower()

    match country:
        case  "guatemala":
            print("the typical food from guatemala is: tamales")

        case  "el salvador":
            print("the typical food from el salvador is: pupusas")

        case  "honduras":
            print("the typical food from honduras is: baleadas")

        case  "nicaragua":
            print("the typical food from nicaragua is: nacatamal")

        case  "costa rica":
            print("the typical food from costa rica is: gallo pinto")


        case _:
           print("That country is not in the list")

else:
    print("Invalid data")
