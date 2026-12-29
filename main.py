import pygame, math

class renderer:
    def __init__(self,render_list=[]):
        self.render_list=render_list
        self.surface=pygame.Surface((500,500))
    def render(self):
        self.surface.fill("black")
        for item in self.render_list:
            item.draw(self.surface)
    
def init_renderer(width=500,height=500):
    pygame.init()
    return pygame.display.set_mode((width,height))
    
class rendered_object:
    def __init__(self,pos=(0,0),pivot_pos=(0,0),angle=0):      
        self.pos=pos
        self.pivot_pos=pivot_pos 
        self.angle=angle
    def draw(self,surface):
        pass
        #no render class to draw

class rendered_line(rendered_object):
    def __init__(self,pos=(0,0),pivot_pos=(0,0),angle=0,length=10):      
        super().__init__(pos,pivot_pos,angle)
        self.length=length
    def draw(self,surface):
        corrected_x=self.pivot_pos[0]*math.cos(math.radians(self.angle))-self.pivot_pos[1]*math.sin(math.radians(self.angle))
        corrected_y=self.pivot_pos[0]*math.sin(math.radians(self.angle))+self.pivot_pos[1]*math.cos(math.radians(self.angle))
        rendered_pos=(self.pos[0]-corrected_x,self.pos[1]-corrected_y)
        final_pos=(rendered_pos[0]+math.cos(math.radians(self.angle))*self.length,rendered_pos[1]+math.sin(math.radians(self.angle))*self.length)
        print(final_pos)
        pygame.draw.line(surface,"white",(self.pos[0]-corrected_x,self.pos[1]-corrected_y),final_pos, 10)
#test code below. Will delete after successful implementation    

screen=init_renderer()
line_1=rendered_line((100,100),(0,20),angle=90, length=100)
main_renderer=renderer([line_1])
while True:
    main_renderer.render()
    line_1.angle+=1
    screen.blit(main_renderer.surface,(0,0))
    for action in pygame.event.get():
        if action.type==pygame.QUIT:
            pygame.quit()
            exit()
    pygame.time.delay(10)
    pygame.display.flip()
