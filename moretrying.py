import pygame
import math
pygame.init()



class Circle:
    def __init__(self,x,y,radius=60,color=(74,44,30)):
        self.x=float(x)
        self.y=float(y)
        self.radius=radius
        self.color=color
        self.velc_x=15
        self.velc_y=-23
        self.dragging=False
        self.e=0.8
        self.grav=0.2
        self.friction=0.07
        self.mouse_history=[]
    
    def start(self,width,height):
        if not self.dragging:
            self.velc_y+=self.grav
            self.y+=self.velc_y
            self.x+=self.velc_x
        
        if self.x<self.radius:
            self.x=self.radius
            self.velc_x=-self.velc_x*self.e
            
        
        if self.x>width-self.radius:
            self.x=width-self.radius
            self.velc_x=-self.velc_x*self.e
        
        if self.y<self.radius:
            self.y=self.radius
            self.velc_y=-self.velc_y*self.e
        


        if self.y>height-self.radius:
            self.y=height-self.radius
            self.velc_y=-self.velc_y*self.e
            if self.velc_x>0:
                self.velc_x-=self.friction
            if self.velc_x<0:
                self.velc_x+=self.friction
            

            if abs(self.velc_y)<0.3 and abs(self.velc_x)<0.3:
                self.velc_y=0
                self.velc_x=0
        

    def DragResponse(self,event):
        if event.type==pygame.MOUSEBUTTONDOWN:
            mx,my=event.pos
            if (mx-self.x)**2+(my-self.y)**2<=self.radius**2:
                self.dragging=True
                self.mouse_history.append((mx,my))
            if len(self.mouse_history)>5:
                self.mouse_history.pop(0)
        
        if event.type==pygame.MOUSEBUTTONUP:
            if self.dragging:
                mx, my=pygame.mouse.get_pos()
                dt=len(self.mouse_history)*max(clock.get_time(),1)/10
                mx1, my1= self.mouse_history[0]
                mx2, my2=self.mouse_history[-1]
                dx=mx2-mx1
                dy=my2-my1
                self.velc_x=(dx/dt)
                self.velc_y=(dy/dt)
               
                self.dragging=False

        
        if self.dragging:
            self.velc_x=0
            self.velc_y=0
            self.x,self.y=pygame.mouse.get_pos()
            
        

    
    def DrawCircle(self,screen):
        pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)

    @staticmethod
    def Collision(circle1,circle2):
        dx=circle1.x-circle2.x
        dy=circle1.y-circle2.y
        distance=math.hypot(dx,dy)
        if circle1.radius+circle2.radius>distance:
            overlap=circle1.radius+circle2.radius-distance
            if overlap<0.5:
                return
            if distance==0:
                circle1.x+=circle2.radius
            nx=dx/distance
            ny=dy/distance

            circle1.x-=nx*(overlap/2)
            circle1.y+=ny*(overlap/2)
            circle2.x+=nx*(overlap/2)
            circle2.y-=ny*(overlap/2)
            
            temp=circle1.velc_y
            circle1.velc_y=circle2.velc_y
            circle2.velc_y=temp

            temp=circle1.velc_x
            circle1.velc_x=circle2.velc_x
            circle2.velc_x=temp


circle=Circle(30,470)
circle1=Circle(150,150)
screen = pygame.display.set_mode((1000,500),pygame.RESIZABLE)
width, height = pygame.display.get_surface().get_size()
running = True
clock=pygame.time.Clock()
while running:
    screen.fill((132,27,145))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type==pygame.VIDEORESIZE:
            width, height = event.w, event.h 
            screen=pygame.display.set_mode((width,height),pygame.RESIZABLE)

        circle.DragResponse(event)
        circle1.DragResponse(event)


    circle.start(width,height)
    circle1.start(width,height)
    circle.DrawCircle(screen)
    circle1.DrawCircle(screen)
    Circle.Collision(circle,circle1)
    
    pygame.display.flip()
    clock.tick(60)  


