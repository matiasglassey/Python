from idlelib.window import add_windows_to_menu

saisieNotes = input("Saisis tes notes pour obtenir ta moyenne : ")

notes = saisieNotes.split(",")

if len(notes) >= 3:
    try:
        tableauNotes = [float(saisieNotes.strip()) for saisieNotes in notes]

        hightestNote = max(tableauNotes)
        lowestNote = min(tableauNotes)
        additionnalNotes = sum(tableauNotes)
        averageNotes = sum(tableauNotes) / len(tableauNotes)


        print("Ta note la plus élevée est de", hightestNote)
        print("Ta note la plus basse est de", lowestNote)
        print("La somme de tes notes est :", additionnalNotes)
        print("Ta moyenne s'élève à :", averageNotes)


    except ValueError:
        print("Toutes les valeurs doivent être des nombres.")
else:
    print("Vous devez saisir au minimum 3 notes, chacunes séparée par des virgules.")


