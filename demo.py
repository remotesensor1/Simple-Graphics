import simple_graphics

screen=simple_graphics.init_renderer()
line_1=simple_graphics.rendered_line((100,100),(50,0),angle=90, length=100)
rectangle_1=simple_graphics.rendered_rectangle((200,200),(0,25),0,100,50,1,"white")
rectangle_2=simple_graphics.rendered_rectangle((200,200),(0,25),0,100,50,1,"white")
main_renderer=simple_graphics.renderer([line_1,rectangle_1,rectangle_2])
while True:
    line_1.angle+=1
    rectangle_1.angle+=1
    rectangle_2.angle+=2
    rectangle_2.pos=rectangle_1.get_location((100,0))
    main_renderer.render()
    screen.blit(main_renderer.surface,(0,0))
    for action in simple_graphics.pygame.event.get():
        if action.type==simple_graphics.pygame.QUIT:
            simple_graphics.pygame.quit()
            exit()
    simple_graphics.pygame.time.delay(10)
    simple_graphics.pygame.display.flip()