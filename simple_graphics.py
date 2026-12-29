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
    def get_location(self,relative_pos=(0,0)):
        converted_x=relative_pos[0]*math.cos(math.radians(self.angle))-relative_pos[1]*math.sin(math.radians(self.angle))
        converted_y=relative_pos[0]*math.sin(math.radians(self.angle))+relative_pos[1]*math.cos(math.radians(self.angle))
        return (self.pos[0]+converted_x,self.pos[1]+converted_y)
class rendered_line(rendered_object):
    def __init__(self,pos=(0,0),pivot_pos=(0,0),angle=0,length=10,thickness=1,color="white"):      
        super().__init__(pos,pivot_pos,angle)
        self.length=length
        self.thickness=thickness
        self.color=color
    def get_coords(self):
        #calculates position based on relative location to pivot and angle
        corrected_x=self.pivot_pos[0]*math.cos(math.radians(self.angle))-self.pivot_pos[1]*math.sin(math.radians(self.angle))
        corrected_y=self.pivot_pos[0]*math.sin(math.radians(self.angle))+self.pivot_pos[1]*math.cos(math.radians(self.angle))
        rendered_pos=(self.pos[0]-corrected_x,self.pos[1]-corrected_y)
        final_pos=(rendered_pos[0]+math.cos(math.radians(self.angle))*self.length,rendered_pos[1]+math.sin(math.radians(self.angle))*self.length)
        self.start=rendered_pos
        self.finish=final_pos
    def draw(self,surface):
        corrected_x=self.pivot_pos[0]*math.cos(math.radians(self.angle))-self.pivot_pos[1]*math.sin(math.radians(self.angle))
        corrected_y=self.pivot_pos[0]*math.sin(math.radians(self.angle))+self.pivot_pos[1]*math.cos(math.radians(self.angle))
        rendered_pos=(self.pos[0]-corrected_x,self.pos[1]-corrected_y)
        final_pos=(rendered_pos[0]+math.cos(math.radians(self.angle))*self.length,rendered_pos[1]+math.sin(math.radians(self.angle))*self.length)
        pygame.draw.line(surface,self.color,(self.pos[0]-corrected_x,self.pos[1]-corrected_y),final_pos, self.thickness)
        self.start=rendered_pos
        self.finish=final_pos
    def get_start(self):
        self.get_coords()
        return self.start
    def get_finish(self):
        self.get_coords()
        return self.finish
#test code below. Will delete after successful implementation    
class rendered_rectangle(rendered_object):
    #steals the rendered_line so it can draw a rectangle out of lines
    #pygame does not support angled rectangles
    def __init__(self,pos=(0,0),pivot_pos=(0,0),angle=0,length=10,height=10,thickness=1,color="white"):
        super().__init__(pos,pivot_pos,angle)
        self.length=length
        self.height=height
        self.thickness=thickness
        self.color=color

    def generate_lines(self):
        #generates the lines that make up the rectangle
        self.lines=[]
        self.lines.append(rendered_line(self.pos,self.pivot_pos,self.angle,self.length,self.thickness,self.color))
        self.lines.append(rendered_line(self.lines[0].get_finish(),(0,0),self.angle+90,self.height,self.thickness,self.color))
        self.lines.append(rendered_line(self.lines[1].get_finish(),(0,0),self.angle+180,self.length,self.thickness,self.color))
        self.lines.append(rendered_line(self.lines[2].get_finish(),(0,0),self.angle-90,self.height,self.thickness,self.color))
    def draw(self,surface):
        self.generate_lines()

        for line in self.lines:
            line.draw(surface)
