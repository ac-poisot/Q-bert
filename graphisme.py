from tkinter import * 

def clavier(event):
    """function to deplace Q*bert on the screen"""
    global coord
    key = event.keysym

    if key == "Up":
        coord = (coord[0], coord[1]-10)
        canvas.coords(rectangle, coord[0], coord[1], coord[0], coord[1]-10)
    elif key == "Down":
        coord = (coord[0], coord[1]+10)
        canvas.coords(rectangle, coord[0], coord[1], coord[0], coord[1]+10)
    elif key == "Right":
        coord = (coord[0]+10, coord[1])
        canvas.coords(rectangle, coord[0]+10, coord[1], coord[0], coord[1])
    elif key == "Left":
        coord = (coord[0]-10, coord[1])
        canvas.coords(rectangle, coord[0]-10, coord[1], coord[0], coord[1])

fenetre = Tk()

# create the screen
photo = PhotoImage(file="frame/cube.png")
canvas = Canvas(fenetre,width=700, height=700)
canvas.create_image(300, 150, anchor=NW, image=photo)
canvas.create_image(250, 225, anchor=NW, image=photo)
canvas.create_image(350, 225, anchor=NW, image=photo)
canvas.create_image(200, 300, anchor=NW, image=photo)
canvas.create_image(300, 300, anchor=NW, image=photo)
canvas.create_image(400, 300, anchor=NW, image=photo)
canvas.create_image(150, 375, anchor=NW, image=photo)
canvas.create_image(250, 375, anchor=NW, image=photo)
canvas.create_image(350, 375, anchor=NW, image=photo)
canvas.create_image(450, 375, anchor=NW, image=photo)
canvas.create_image(100, 450, anchor=NW, image=photo)
canvas.create_image(200, 450, anchor=NW, image=photo)
canvas.create_image(300, 450, anchor=NW, image=photo)
canvas.create_image(400, 450, anchor=NW, image=photo)
canvas.create_image(500, 450, anchor=NW, image=photo)
canvas.create_image(50, 525, anchor=NW, image=photo)
canvas.create_image(150, 525, anchor=NW, image=photo)
canvas.create_image(250, 525, anchor=NW, image=photo)
canvas.create_image(350, 525, anchor=NW, image=photo)
canvas.create_image(450, 525, anchor=NW, image=photo)
canvas.create_image(550, 525, anchor=NW, image=photo)
canvas.create_image(0, 600, anchor=NW, image=photo)
canvas.create_image(100, 600, anchor=NW, image=photo)
canvas.create_image(200, 600, anchor=NW, image=photo)
canvas.create_image(300, 600, anchor=NW, image=photo)
canvas.create_image(400, 600, anchor=NW, image=photo)
canvas.create_image(500, 600, anchor=NW, image=photo)
canvas.create_image(600, 600, anchor=NW, image=photo)

coord = (350,350)
# qbert = PhotoImage(file="frame/qbert_base.png")
rectangle = canvas.create_rectangle(50,50,25,25,fill="violet")
canvas.focus_set()
canvas.bind("<Key>",clavier)
canvas.pack()

fenetre.mainloop()