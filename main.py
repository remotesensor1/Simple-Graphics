import pygame, math

class renderer:
    def __init__(self,render_list=[]):
        self.render_list=render_list
        self.surface=pygame.Surface((500,500))
    def render(self):
        for item in self.render_list:
            item.render(self.surface)
    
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
        corrected_x=self.pivot_pos[0]*math.cos(math.degrees(self.angle))-self.pivot_pos[1]*math.sin(math.degrees(self.angle))
        corrected_y=self.pivot_pos[0]*math.sin(math.degrees(self.angle))+self.pivot_pos[1]*math.cos(math.degrees(self.angle))
        pygame.draw.line(surface,"white",(self.pos[0]-corrected_x,self.pos[1]-corrected_y),(0,0))

#test code below. Will delete after successful implementation    

screen=init_renderer()
main_renderer=renderer([rendered_line((10,10))])
while True:
    main_renderer.render()
    screen.blit(main_renderer.surface,(0,0))
    pygame.display.flip()
